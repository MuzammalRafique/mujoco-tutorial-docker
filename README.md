# MuJoCo Tutorials – Dockerized Development Environment

**A reproducible, containerized environment for running MuJoCo physics simulation tutorials using Docker, Python, JupyterLab, and Visual Studio Code.**

## 1. Overview

This project provides a Docker-based development environment for running MuJoCo physics simulation tutorials.

The primary objective is to simplify the setup process and provide a consistent environment across different computers. By using a preconfigured Docker image, users can access the tutorials without manually installing Python, MuJoCo, `uv`, or the project's dependencies.

The environment supports interactive notebook execution through JupyterLab and integration with Visual Studio Code.

## 2. Key Features

- **Containerized Environment:** Run the tutorials in a preconfigured Docker container.
- **Reproducible Setup:** Maintain a consistent software environment across different systems.
- **MuJoCo Integration:** Execute physics simulation tutorials and examples.
- **JupyterLab Support:** Run and interact with tutorial notebooks through a web browser.
- **Visual Studio Code Integration:** Connect to the Docker-hosted Jupyter server for notebook development.
- **Offscreen Rendering:** Support MuJoCo offscreen rendering through OSMesa.
- **Portable Distribution:** Share the prebuilt Docker image to simplify deployment on other computers.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Docker | Containerization and environment management |
| Python | Programming language |
| MuJoCo | Physics simulation |
| JupyterLab | Interactive notebook environment |
| Visual Studio Code | Development environment |
| uv | Python dependency management |
| OSMesa | Offscreen rendering support |

## 4. System Requirements

To use the prebuilt Docker image, you need:

- Docker Desktop
- Visual Studio Code (optional)
- VS Code Python extension (optional)
- VS Code Jupyter extension (optional)

**Note:** Python, MuJoCo, `uv`, and the project dependencies do not need to be installed separately when using the prebuilt Docker image.

## 5. Running the Prebuilt Docker Image

This is the recommended approach for users who want to run the tutorials without building the environment themselves.

### Step 1 – Obtain the Docker Image

Download or copy the following file to your computer:

`mujoco-tutorial-image.tar`

The image can be shared through USB, cloud storage, or another file-sharing service.

### Step 2 – Load the Docker Image

Open PowerShell in the directory containing the image file and execute:

```powershell
docker load -i mujoco-tutorial-image.tar
```

Docker will import the image into the local image repository.

### Step 3 – Start the Container

Execute:

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8888:8888 mujoco-tutorial:1.1
```

This starts the container and exposes the JupyterLab service on the local machine.

### Step 4 – Access JupyterLab

Open a web browser and navigate to:

**http://localhost:8888**

JupyterLab provides access to the available tutorial notebooks, including:

- `mujoco-intro.ipynb`
- `inverse-kinematics.ipynb`

Open a notebook and execute its cells to explore the MuJoCo simulations.

## 6. Visual Studio Code Integration

The Docker-hosted Jupyter server can also be accessed through Visual Studio Code.

1. Open Visual Studio Code.
2. Install the Python and Jupyter extensions.
3. Open the project notebooks.
4. Select **Select Kernel**.
5. Choose **Select Another Kernel**.
6. Select **Existing Jupyter Server**.
7. Enter the following server address:

   `http://localhost:8888`

8. Select the connected server.
9. Execute notebook cells using `Shift + Enter`.

**Important:** Select the existing Docker-hosted Jupyter server as the notebook kernel. This ensures that notebook code runs inside the configured Docker environment rather than a local Python installation.

## 7. Building the Docker Image from Source

Users who want to modify the project or create their own Docker image can build the environment directly from the repository.

### Step 1 – Clone the Repository

```powershell
git clone https://github.com/MuzammalRafique/mujoco-tutorial-docker.git
cd mujoco-tutorial-docker
```

### Step 2 – Build the Docker Image

Ensure Docker Desktop is running, then execute:

```powershell
docker build --platform linux/amd64 -t mujoco-tutorial:1.1 .
```

### Step 3 – Start the Container

```powershell
docker run -d --name mujoco-tutorial -p 127.0.0.1:8888:8888 mujoco-tutorial:1.1
```

### Step 4 – Access the Environment

Open:

`http://localhost:8888`

The JupyterLab environment will be available in your browser.

## 8. Useful Docker Commands

The following commands help manage the Docker container:

**Check running containers**
```powershell
docker ps
```

**View container logs**
```powershell
docker logs mujoco-tutorial
```

**Stop the container**
```powershell
docker stop mujoco-tutorial
```

**Start the container again**
```powershell
docker start mujoco-tutorial
```

**Remove the container**
```powershell
docker rm -f mujoco-tutorial
```

**List available Docker images**
```powershell
docker images
```

## 9. Technical Notes and Limitations

- Docker Desktop must be running before starting the container.
- The prebuilt image targets the **Linux AMD64** platform.
- The Docker image includes the required Linux environment and Python dependencies.
- MuJoCo rendering is configured to use OSMesa for offscreen rendering.
- Native interactive MuJoCo graphics windows are not configured in the current setup.
- The prebuilt Docker image and GitHub source repository are distributed separately.
- To modify the tutorials or rebuild the environment, clone the repository and build a new image.

## 10. Acknowledgements

The tutorial material is based on the MuJoCo tutorial project developed by **SE for Industrial Applications – IT:U**.

This repository focuses on providing a Dockerized development environment to simplify the setup, execution, and distribution of the tutorials.

**Original project:**  
https://github.com/SE-for-Industrial-Applications-IT-U/mujoco-tutorial

Please refer to the original project and individual asset licenses for applicable attribution and usage conditions.

---

**Repository:** https://github.com/MuzammalRafique/mujoco-tutorial-docker
