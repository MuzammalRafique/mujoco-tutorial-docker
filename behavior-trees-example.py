from pathlib import Path
import mujoco
import mujoco.viewer
import numpy as np
from enum import Enum
from loop_rate_limiters import RateLimiter
import mink

_HERE = Path(__file__).parent
_XML = _HERE / "assets"/"universal_robots_ur5e" / "scene.xml"
GRIPPER_XML = _HERE / "assets" / "robotiq_2f85" / "2f85.xml"

RED_TARGET = np.array([0.3, 0.3, 0.05])
YELLOW_TARGET = np.array([0.3, -0.3, 0.05])
NO_TARGET= np.array([0.3, -0.3, 0.3])
GRIPPER_COLLISION=False
ctrl_max=255
ctrl_min=0
APPROACH_HEIGHT=0.10
LIFT_HEIGHT=0.15
RELEASE= False


class Status(Enum):
    SUCCESS = 0
    RUNNING = 1
    FAILURE = 2
 
 

class Sequence:

    def __init__(self, children):
        self.children = children
        self.current_child = 0

    def tick(self, ctx):

        while self.current_child < len(self.children):

            child = self.children[self.current_child]
            status = child.tick(ctx)

            if status == Status.RUNNING:
                return Status.RUNNING

            if status == Status.FAILURE:
                self.current_child = 0
                return Status.FAILURE

            self.current_child += 1
        #self.current_child = 0  ##addd
        return Status.SUCCESS

 
class Selector:
 
    def __init__(self, children):
        self.children = children
 
    def tick(self, ctx):
 
        for child in self.children:
 
            status = child.tick(ctx)
 
            if status != Status.FAILURE:
                return status
 
        return Status.FAILURE
 
 
class Condition:
 
    def __init__(self, fn):
        self.fn = fn
 
    def tick(self, ctx):
        return Status.SUCCESS if self.fn(ctx) else Status.FAILURE
 
 
class Action:
 
    def __init__(self, fn):
        self.fn = fn
 
    def tick(self, ctx):
        return self.fn(ctx)
 

def tracking_red_cube_reached(ctx):
    state = ctx["state"]
    hover_goal = state.red_pos + np.array(
        [0.0, 0.0, APPROACH_HEIGHT]
    )

    return np.linalg.norm(ctx["tcp_point"] - hover_goal) < 0.02

def tracking_red_cube(ctx):
    state = ctx["state"]

    ctx["goal"] = state.red_pos + np.array(
        [0.0, 0.0, APPROACH_HEIGHT]
    )

    ctx["branch"] = "TRACK_RED"

    return Status.RUNNING


def is_at_red_cube(ctx):
    state=ctx["state"]
    return np.linalg.norm(ctx["tcp_point"]-state.red_pos)<0.01
        

def go_to_red_cube(ctx):
    state=ctx["state"]
    ctx["goal"] = state.red_pos
    ctx["branch"] = "GO_RED"
    return Status.RUNNING

    


def pick_red_cube(ctx):
    state = ctx["state"]

    ctx["gripper_ctrl"] = ctrl_max
    ctx["goal"] = state.red_pos + np.array([0.0, 0.0, 0.01])
    ctx["branch"] = "GRASP_RED"

    if state.grasp_start_time is None:
        state.grasp_start_time = ctx["t"]
        state.grasp_position = ctx["goal"].copy()

    if ctx["t"] - state.grasp_start_time < 1.0:
        return Status.RUNNING

    return Status.SUCCESS


def grasping_complete(ctx):
    state = ctx["state"]

    return (
        state.grasp_start_time is not None
        and ctx["t"] - state.grasp_start_time >= 1.0
    )

def track_yellow_cube(ctx):

    state = ctx["state"]

    hover_goal = state.yellow_pos + np.array(
        [0.0, 0.0, 2 * APPROACH_HEIGHT]
    )

    distance = np.linalg.norm(ctx["tcp_point"] - hover_goal)

    if distance > 0.01:
        ctx["goal"] = hover_goal.copy()
        ctx["branch"] = "TRACK_YELLOW"
        return Status.RUNNING
    return Status.SUCCESS


def is_above_yellow_cube(ctx):
    state = ctx["state"]
    
    hover_goal = state.yellow_pos + np.array(
            [0.0, 0.0, 2 * APPROACH_HEIGHT]
        )
    
    return (np.linalg.norm(ctx["tcp_point"] - hover_goal)<0.01)

def yellow_cube_dropped(ctx):
    state = ctx["state"]

    return (
        state.release_start_time is not None
        and ctx["t"] - state.release_start_time >= 1.0
    )

def release_above_yellow(ctx):
    state=ctx["state"]

    # Robot has reached yellow hover position
    state.release_active = True

    ctx["gripper_ctrl"] = ctrl_min
    ctx["goal"] = state.yellow_pos + np.array(
            [0.0, 0.0, 2 * APPROACH_HEIGHT]
        )

    if state.release_start_time is None:
        state.release_start_time = ctx["t"]

    if ctx["t"] - state.release_start_time < 1.0:
        ctx["branch"] = "RELEASE_GRIPPER"
        return Status.RUNNING

    ctx["branch"] = "RELEASE_COMPLETE"
    return Status.SUCCESS

def is_home(ctx):
    return np.linalg.norm(
        ctx["tcp_point"] - NO_TARGET
    ) < 0.01

def go_home(ctx):
    ctx["goal"] = NO_TARGET
    ctx["branch"] = "GO_HOME"
    return Status.RUNNING

 
behavior_tree = Sequence([
    Sequence([
        Selector([Condition(tracking_red_cube_reached), Action(tracking_red_cube)]),
        Selector([Condition(is_at_red_cube), Action(go_to_red_cube)]),
        Selector([Condition(grasping_complete), Action(pick_red_cube)]),
        Selector([Condition(is_above_yellow_cube), Action(track_yellow_cube)]),
        Selector([Condition(yellow_cube_dropped), Action(release_above_yellow)]),
        Selector([Condition(is_home), Action(go_home)]),
    ]),

])


class WorldState:
 
    def __init__(self):

        self.red_pos=RED_TARGET.copy()
        self.yellow_pos=YELLOW_TARGET.copy()
        self.goal=NO_TARGET.copy()
        self.red_quat=None
        self.yellow_quat=None
        self.gripper_ctrl=ctrl_min
        self.grasp_start_time=None
        self.grasp_position=None
        self.release_start_time=None
        self.release_active=RELEASE


world_state = WorldState()
 
def update_world(t, data):

    world_state.red_pos= data.qpos[RED_BLOCK_QPOS_ADDR:RED_BLOCK_QPOS_ADDR + 3].copy()
    world_state.red_quat=data.qpos[RED_BLOCK_QPOS_ADDR + 3:RED_BLOCK_QPOS_ADDR + 7].copy()

    world_state.yellow_pos= data.qpos[YELLOW_BLOCK_QPOS_ADDR:YELLOW_BLOCK_QPOS_ADDR + 3].copy()
    world_state.yellow_quat=data.qpos[YELLOW_BLOCK_QPOS_ADDR + 3:YELLOW_BLOCK_QPOS_ADDR + 7].copy()
    return world_state



def get_subtree_body_ids(m, root_id):
    ids = {root_id}
    changed = True
    while changed:
        changed = False
        for b in range(m.nbody):
            if b not in ids and m.body_parentid[b] in ids:
                ids.add(b)
                changed = True
    return sorted(ids)
    
def checkGripperCollision(model):
    gripper_root_id = model.body("gripper/base").id
    gripper_body_ids = [
        b for b in range(model.nbody)
        if b == gripper_root_id or model.body_parentid[b] == gripper_root_id
    ]
    
    gripper_geoms = [
        g
        for b in get_subtree_body_ids(model, gripper_root_id)
        for g in mink.get_body_geom_ids(model, b)
        if model.geom_contype[g] != 0 or model.geom_conaffinity[g] != 0
    ]
    return gripper_geoms

def addblock(spec, blockname, position, blocksize, rgb):
    block = spec.worldbody.add_body(name=blockname, pos=position)
    jointname=blockname+"_free"
    block.add_freejoint(name=blockname+"_free")
    block.add_geom(
        name=blockname,
        type=mujoco.mjtGeom.mjGEOM_BOX,
        size=blocksize,
        mass=0.08,
        rgba=rgb,
    )
    return spec

if __name__ == "__main__":

    arm_spec = mujoco.MjSpec.from_file(str(_XML))
    gripper_spec = mujoco.MjSpec.from_file(str(GRIPPER_XML))

    # Match Robotiq 2F-85 contact solver settings to silence attach warning & stabilize grasps
    arm_spec.option.impratio = 10
    arm_spec.option.cone = mujoco.mjtCone.mjCONE_ELLIPTIC

    # Attach the gripper
    attach_site = arm_spec.site("attachment_site")
    arm_spec.attach(gripper_spec, prefix="gripper/", site=attach_site)

    # Add a TCP site on the gripper base frame
    gripper_base = arm_spec.body("gripper/base")

    
    if gripper_base is not None:
        tcp_site = gripper_base.add_site(
            name="tcp_site",
            pos=[0.0, 0.0, 0.145],
            size=[0.008],
            rgba=[0, 1, 0, 1],
        )
        print("name:", gripper_base.name)
        print("pos:", gripper_base.pos)
        print("name:", tcp_site.name)
        print("pos:", tcp_site.pos)

    # Add red block to worldbody
    rgb_red=[0.92, 0.12, 0.12, 1.0]
    size=[0.02, 0.02, 0.02]

    arm_spec=addblock(arm_spec.copy(), "red_block", RED_TARGET, size, rgb_red)

    rgb_yellow=[0.92, 0.92, 0.12, 1.0]
    arm_spec=addblock(arm_spec.copy(), "yellow_block", YELLOW_TARGET, size, rgb_yellow)


    target_body = arm_spec.worldbody.add_body(
    name="target",
    mocap=True,
    pos=[0.3, 0.3, 0.2],
    )

    target_body.add_geom(
        type=mujoco.mjtGeom.mjGEOM_SPHERE,
        size=[0.01],
        rgba=[0, 1, 0, 0.25],
        contype=0,
        conaffinity=0,
    )
    model = arm_spec.compile()

    # Physical simulation data
    data = mujoco.MjData(model)

    # Independent IK configuration and data
    configuration = mink.Configuration(model)

    # Initialize physical robot at home
    mujoco.mj_resetDataKeyframe(model, data, model.key("home").id)

    # Synchronize IK configuration with physical robot
    configuration.data.qpos[:] = data.qpos
    mujoco.mj_forward(model, configuration.data)

    joint_names = [
    "shoulder_pan_joint",
    "shoulder_lift_joint",
    "elbow_joint",
    "wrist_1_joint",
    "wrist_2_joint",
    "wrist_3_joint",
    ]

    actuator_names = [
        "shoulder_pan",
        "shoulder_lift",
        "elbow",
        "wrist_1",
        "wrist_2",
        "wrist_3",
    ]

    joint_qpos_addresses = np.array([
        model.joint(name).qposadr for name in joint_names
    ])

    actuator_ids = np.array([
        model.actuator(name).id for name in actuator_names
    ])

    RED_BLOCK_JOINT_ID = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "red_block_free")
    RED_BLOCK_QPOS_ADDR = model.jnt_qposadr[RED_BLOCK_JOINT_ID]
    YELLOW_BLOCK_JOINT_ID = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, "yellow_block_free")
    YELLOW_BLOCK_QPOS_ADDR = model.jnt_qposadr[YELLOW_BLOCK_JOINT_ID]

    tasks = [
        end_effector_task := mink.FrameTask(
            frame_name="tcp_site",
            frame_type="site",
            position_cost=1.0,
            orientation_cost=1.0,
            lm_damping=1e-6,
        ),
        posture_task := mink.PostureTask(model, cost=1e-3),
    ]

    print(model.body("gripper/base").id)

    wrist_3_body = model.body("wrist_3_link").id
    wrist_3_geoms = [
        g for g in mink.get_body_geom_ids(model, wrist_3_body)
        if model.geom_group[g] == 3
    ]
    collision_pairs = [(wrist_3_geoms, ["floor"])]

    if GRIPPER_COLLISION:
        gripper_geoms=checkGripperCollision(model) 
        collision_pairs = [(wrist_3_geoms, ["floor"]), (gripper_geoms,["floor"])]
    

    limits = [
        mink.ConfigurationLimit(model=model),
        mink.CollisionAvoidanceLimit(model=model,geom_pairs=collision_pairs,minimum_distance_from_collisions=0.01,
        collision_detection_distance=0.03,gain=0.5,)
    ]

    max_velocities = {
        "shoulder_pan_joint": 2*np.pi,
        "shoulder_lift_joint": 2*np.pi,
        "elbow_joint": 2*np.pi,
        "wrist_1_joint": 2*np.pi,
        "wrist_2_joint": 2*np.pi,
        "wrist_3_joint": 2*np.pi,
    }
    velocity_limit = mink.VelocityLimit(model, max_velocities)
    limits.append(velocity_limit)
    gripper_id = mujoco.mj_name2id(
                model,
                mujoco.mjtObj.mjOBJ_ACTUATOR,
                "gripper/fingers_actuator"
            )
    ctrl_min, ctrl_max = model.actuator_ctrlrange[gripper_id]


    solver = "daqp"

    red_initial_pos = data.qpos[
            RED_BLOCK_QPOS_ADDR:RED_BLOCK_QPOS_ADDR + 3
        ].copy()

    yellow_initial_pos = data.qpos[
            YELLOW_BLOCK_QPOS_ADDR:YELLOW_BLOCK_QPOS_ADDR + 3
        ].copy()

    tcp_id = model.site("tcp_site").id

    mocap_id = model.body("target").mocapid[0]
    if mocap_id < 0:
                raise ValueError("Target is not a mocap body")

    with mujoco.viewer.launch_passive(
        model=model, data=data, show_left_ui=False, show_right_ui=False
    ) as viewer:
        mujoco.mjv_defaultFreeCamera(model, viewer.cam)

        # Initialize to the home keyframe.
        configuration.update_from_keyframe("home")
        posture_task.set_target(configuration.q)

        rate = RateLimiter(frequency=200.0, warn=False)


        t=0.0

        downward_rot = mink.SO3.from_rpy_radians(np.pi, 0.0, 0.0)

        while viewer.is_running():
            t += rate.dt
            state = update_world(t, data)

            ctx = {
                "tcp_point": data.site_xpos[tcp_id].copy(),
                "goal": state.goal.copy(),
                "gripper_ctrl": state.gripper_ctrl,
                "state": state,
                "t": t,
            }
            behavior_tree.tick(ctx)
            state.gripper_ctrl = ctx["gripper_ctrl"]
            if int(t * 200) % 50 == 0:
                print(f"t={t:.2f} branch={ctx.get('branch')} dist_red={np.linalg.norm(ctx['tcp_point'] - state.red_pos):.3f}")

            # 1. Sync Mink configuration with physical robot state
            configuration.update(data.qpos)

            # 2. Build target pose and update visual mocap marker (optional)
            T_wt = mink.SE3.from_rotation_and_translation(downward_rot, ctx["goal"])
            data.mocap_pos[mocap_id] = T_wt.translation()
            data.mocap_quat[mocap_id] = T_wt.rotation().wxyz
            end_effector_task.set_target(T_wt)

            # 3. Solve IK, integrate, and send joint + gripper commands
            vel = mink.solve_ik(configuration, tasks, rate.dt, solver, limits=limits)
            configuration.integrate_inplace(vel, rate.dt)

            data.ctrl[actuator_ids] = np.asarray(configuration.q[joint_qpos_addresses][:6]).reshape(-1)
            data.ctrl[gripper_id] = ctx["gripper_ctrl"]

            # 4. Step physics and viewer
            mujoco.mj_step(model, data)
            viewer.sync()
            rate.sleep()