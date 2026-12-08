# MuJoCo Tutorial – Docker Setup

## 1. Requirements

Install:
- Docker Desktop
- Visual Studio Code (optional)
- VS Code Python and Jupyter extensions (optional, for notebooks)

You do NOT need to install Python, MuJoCo, uv, or the project dependencies separately.

## 2. Load the Docker Image

Copy `mujoco-tutorial-image.tar` to your computer.

Open PowerShell in the folder containing the file and run:

```powershell
docker load -i mujoco-tutorial-image.tar
```

## 3. Start the Container

Run:

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8888:8888 mujoco-tutorial:1.1
```

If your image has a different tag, replace `1.1` with that tag.

## 4. Open JupyterLab

Open your browser and visit:

http://localhost:8888

You can open and run:
- mujoco-intro.ipynb
- inverse-kinematics.ipynb

## 5. Use VS Code

1. Open VS Code.
2. Install the Python and Jupyter extensions.
3. Open the project notebooks.
4. Select Kernel.
5. Connect to the existing Jupyter server.
6. Enter:

http://localhost:8888

7. Run notebook cells using Shift + Enter.

## 6. Useful Docker Commands

Check running containers:

```powershell
docker ps
```

Stop the container:

```powershell
docker stop mujoco-tutorial
```

Start it again:

```powershell
docker start mujoco-tutorial
```

View logs:

```powershell
docker logs mujoco-tutorial
```

Remove the container:

```powershell
docker rm -f mujoco-tutorial
```

## 7. Important Notes

- Docker Desktop must be running before starting the container.
- The image contains the Linux environment and installed Python dependencies.
- The Docker image is built for Linux AMD64.
- Keep the original project folder if you want to edit the tutorials or rebuild the image.
- The image file can be shared with other users through USB or cloud storage.
# MuJoCo Tutorials – Dockerized Development Environment

**A reproducible, containerized environment for running MuJoCo physics simulation tutorials using Docker, Python, JupyterLab, and Visual Studio Code.**
