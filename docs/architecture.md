5. System Architecture
The project uses a containerized architecture in which Docker provides the runtime environment and JupyterLab provides access to the tutorials.

The general workflow is:

Docker builds an image containing the Python runtime, system libraries, and project dependencies.
The Docker container starts JupyterLab.
JupyterLab makes the project notebooks available through port 8888.
Users access the notebooks through a web browser or connect Visual Studio Code to the running Jupyter server.
Python code executes inside the Docker container rather than the host computer's local Python environment.
MuJoCo performs the simulation calculations, while the configured rendering backend supports off-screen rendering.
Architecture Overview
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
Important: The current configuration is designed for headless/off-screen rendering. It does not automatically provide a native interactive graphical MuJoCo viewer.
