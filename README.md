
## 1. Project Overview

This project provides a Docker-based development environment for running and exploring MuJoCo physics simulation tutorials.

Setting up a robotics simulation environment can be challenging because it often requires installing Python, configuring simulation libraries, managing dependencies, and resolving graphics-related issues. Different operating systems and Python environments can also produce inconsistent results.

This project addresses these challenges by packaging the required software environment into a Docker image. It provides a consistent setup that allows users to run MuJoCo tutorials without manually installing Python, MuJoCo, or the individual project dependencies on their host computer.

The environment uses Docker for containerization, Python for simulation development, JupyterLab for notebook execution, and Visual Studio Code for an integrated development workflow.

The project is based on the original MuJoCo tutorial materials developed by the Institute of Technology, University of Applied Sciences (IT:U), with Docker integration and environment configuration added as part of this project.

## 2. Project Objectives

The main objectives are:

- Simplify the installation and configuration of MuJoCo.
- Provide a reproducible Python environment through Docker.
- Reduce dependency conflicts between different development systems.
- Enable users to execute simulation tutorials through JupyterLab.
- Support notebook development through Visual Studio Code.
- Make the environment easier to distribute and reuse.
- Document the setup process so that other students and developers can reproduce it.

## 3. Key Features

- **Docker containerization:** Packages the development environment into a portable container.
- **Python 3.14:** Provides the Python runtime used by the project.
- **MuJoCo integration:** Supports physics-based simulation and robotics tutorials.
- **Dependency management:** Uses `uv` and `uv.lock` for reproducible dependency installation.
- **JupyterLab support:** Allows users to execute and explore Jupyter notebooks.
- **VS Code integration:** Connects Visual Studio Code to the Jupyter server running inside Docker.
- **Off-screen rendering:** Uses the OSMesa rendering backend for supported headless rendering workflows.
- **Portable deployment:** Allows the Docker image to be shared and loaded on compatible systems.
- **Documented workflow:** Includes setup, execution, and troubleshooting instructions.

## 4. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.14 | Main programming language |
| MuJoCo | Physics simulation engine |
| Docker | Containerization and environment isolation |
| JupyterLab | Interactive notebook execution |
| Visual Studio Code | Development environment |
| uv | Python dependency and environment management |
| NumPy | Numerical computation |
| Matplotlib | Data visualization |
| MediaPy | Media and simulation video handling |
| FFmpeg | Video processing support |

## 5. System Architecture

The project uses a containerized architecture in which Docker provides the runtime environment and JupyterLab provides access to the tutorials.

The general workflow is:

1. Docker builds an image containing the Python runtime, system libraries, and project dependencies.
2. The Docker container starts JupyterLab.
3. JupyterLab makes the project notebooks available through port 8888.
4. Users access the notebooks through a web browser or connect Visual Studio Code to the running Jupyter server.
5. Python code executes inside the Docker container rather than the host computer's local Python environment.
6. MuJoCo performs the simulation calculations, while the configured rendering backend supports off-screen rendering.

### Architecture Overview

```text
              User / Developer
                     |
          +----------+----------+
          |                     |
      Web Browser           VS Code
          |                     |
          +----------+----------+
                     |
              Jupyter Server
              Port 8888
                     |
              Docker Container
                     |
          +----------+----------+
          |                     |
       Python 3.14          JupyterLab
          |
       MuJoCo
          |
   Physics Simulation
          |
   Off-screen Rendering
        (OSMesa)
```

**Important:** The current configuration is designed for headless/off-screen rendering. It does not automatically provide a native interactive graphical MuJoCo viewer.

## 6. Repository Structure

```text
mujoco-tutorial-docker/
│
├── .github/
│   └── workflows/
│       └── docker-build.yml
│
├── assets/
│   ├── franka_emika_panda/
│   ├── robotiq_2f85/
│   └── universal_robots_ur5e/
│
├── docs/
│   ├── architecture.md
│   ├── installation.md
│   ├── vscode-setup.md
│   └── troubleshooting.md
│
├── images/
│
├── notebooks/
│   ├── mujoco-intro.ipynb
│   └── inverse-kinematics.ipynb
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── pyproject.toml
├── uv.lock
├── README.md
└── main.py
```

The repository contains the Docker configuration, Python dependency definitions, simulation assets, documentation, and Jupyter notebooks.

## 7. System Requirements

### Required

- Docker Desktop or a compatible Docker Engine installation.
- A computer capable of running Linux AMD64 containers.
- Internet access for downloading the Docker image or building it.

### Optional

- Visual Studio Code.
- VS Code Python extension.
- VS Code Jupyter extension.
- A modern web browser.

**You do not need to install Python, MuJoCo, uv, or the project dependencies separately when using the prebuilt Docker image.**

## 8. Getting Started

There are two ways to use this project:

1. Download and load the prebuilt Docker image.
2. Build the Docker image yourself from the source code.

### Option A: Use the Prebuilt Docker Image

This is the recommended approach for users who simply want to run the tutorials.

#### Step 1: Install Docker Desktop

Download and install Docker Desktop:

https://www.docker.com/products/docker-desktop/

Start Docker Desktop and make sure the Docker engine is running.

#### Step 2: Download the Docker Image

Download `mujoco-tutorial-image.tar` from the project's GitHub Releases section, if a release containing the image is available.

The image archive is distributed separately from the source code because it contains large binary layers.

#### Step 3: Load the Docker Image

Open PowerShell in the folder containing the downloaded archive and execute:

```powershell
docker load -i mujoco-tutorial-image.tar
```

This imports the Docker image into your local Docker environment.

#### Step 4: Start the Container

Run:

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8888:8888 mujoco-tutorial:1.1
```

If the downloaded image uses a different tag, replace `1.1` with the correct tag.

#### Step 5: Open JupyterLab

Open your browser and visit:

http://localhost:8888

JupyterLab should display the project files and notebooks.

### Option B: Build the Docker Image from Source

This approach is recommended for developers who want to understand, modify, or extend the environment.

#### Step 1: Clone the Repository

```powershell
git clone https://github.com/MuzammalRafique/mujoco-tutorial-docker.git
cd mujoco-tutorial-docker
```

#### Step 2: Build the Docker Image

```powershell
docker build --platform linux/amd64 -t mujoco-tutorial:1.1 .
```

Docker will download the required base image, install system dependencies, configure the Python environment, and install the project dependencies.

#### Step 3: Start the Container

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8888:8888 mujoco-tutorial:1.1
```

#### Step 4: Access JupyterLab

Open:

http://localhost:8888

The notebooks are now available inside the container.

## 9. Connecting Visual Studio Code

Visual Studio Code can connect to the Jupyter server running inside Docker.

This allows developers to edit and execute notebooks using VS Code while keeping Python and MuJoCo execution inside the container.

### Setup Instructions

1. Install Visual Studio Code.
2. Install the Microsoft Python extension.
3. Install the Microsoft Jupyter extension.
4. Open the project folder in VS Code.
5. Open one of the `.ipynb` notebook files.
6. Select the kernel option in the notebook toolbar.
7. Choose **Select Another Kernel**.
8. Select **Existing Jupyter Server**.
9. Enter the server address:

```text
http://localhost:8888
```

10. Select the connected Jupyter server.
11. Execute notebook cells using `Shift + Enter`.

**Important:** Make sure the Docker container is running before connecting VS Code. The notebook must use the Docker-hosted Jupyter server rather than a local Windows Python environment.

## 10. Available Tutorials

The repository includes two main Jupyter notebook tutorials.

### Tutorial 1: MuJoCo Introduction

File: `notebooks/mujoco-intro.ipynb`

Introduces the MuJoCo simulation environment and provides a starting point for understanding physics-based simulation.

### Tutorial 2: Inverse Kinematics

File: `notebooks/inverse-kinematics.ipynb`

Explores inverse kinematics concepts and their application to robotic systems.

**Recommended learning sequence:**

1. Complete the MuJoCo Introduction notebook.
2. Continue with the Inverse Kinematics notebook.

The repository also includes robot simulation assets for supported models, including Franka Emika Panda, Robotiq 2F-85, and Universal Robots UR5e. Refer to the relevant asset documentation and licenses.

## 11. Useful Docker Commands

Check running containers:

```powershell
docker ps
```

View container logs:

```powershell
docker logs mujoco-tutorial
```

Stop the container:

```powershell
docker stop mujoco-tutorial
```

Start an existing container:

```powershell
docker start mujoco-tutorial
```

Remove the container:

```powershell
docker rm -f mujoco-tutorial
```

List available Docker images:

```powershell
docker images
```

## 12. Troubleshooting

### Docker container is not starting

Check that Docker Desktop is running.

```powershell
docker ps -a
```

Review the container logs:

```powershell
docker logs mujoco-tutorial
```

### Port 8888 is already in use

Another application may already be using port 8888.

Use another host port:

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8889:8888 mujoco-tutorial:1.1
```

Then open:

http://localhost:8889

### VS Code is using the wrong Python environment

Check that the notebook is connected to the existing Jupyter server at:

```text
http://localhost:8888
```

Do not select the local Windows `.venv` kernel if you want execution inside Docker.

### MuJoCo rendering errors

The Docker image configures:

```dockerfile
ENV MUJOCO_GL=osmesa
```

This selects the OSMesa off-screen rendering backend.

Make sure the rendering backend is configured before importing MuJoCo in Python. This setup is intended for supported headless rendering, not native interactive desktop rendering.

### Container already exists

If Docker reports that a container with the same name already exists, inspect it:

```powershell
docker ps -a
```

If you no longer need the old container, remove it:

```powershell
docker rm -f mujoco-tutorial
```

Then run the container again.

## 13. Future Improvements

Potential improvements for future versions include:

- Automated Docker image publishing through GitHub Actions.
- Automated notebook execution and validation.
- Publishing versioned Docker images through GitHub Container Registry.
- Adding screenshots and simulation demonstrations.
- Supporting additional robotics models and simulation examples.
- Improving graphics support and exploring interactive visualization options.
- Providing automated setup scripts for Windows, Linux, and macOS.
- Expanding the documentation with more examples and development instructions.

## 14. Acknowledgements and Attribution

This project builds upon the original MuJoCo tutorial materials provided by:

**Institute of Technology, University of Applied Sciences (IT:U)**

Original repository:

https://github.com/SE-for-Industrial-Applications-IT-U/mujoco-tutorial

The original tutorial authors and contributors retain attribution for their work. Docker integration, environment configuration, and associated documentation are developed as part of this project.

Robot models and simulation assets are included subject to their respective licenses and attribution requirements. Please consult the individual license files in the `assets/` directories before redistributing these materials.

This project is an independent Docker-based implementation and is not an official IT:U release.

## 15. Author and Project Information

**Project:** MuJoCo Tutorials – Dockerized Development Environment

**Repository:** https://github.com/MuzammalRafique/mujoco-tutorial-docker

**Purpose:** Reproducible robotics simulation environment for learning, development, and experimentation.

**Main focus areas:** Docker, Python, MuJoCo, robotics simulation, JupyterLab, and reproducible development environments.

---

**If you find this project useful, feel free to explore the repository, run the tutorials, and contribute improvements.**
