<h1>Requirements</h1>

You need the following to run the tutorials. 
- uv 
- ffmpeg
- Recommended: Git
- Recommended: Visual Studio Code (VS Code), for ease of use https://code.visualstudio.com/download

<h2>uv (required)</h2>

Make sure `uv` is installed.

`uv` is a package manager for Python. It creates a project-local virtual environment (.venv) and installs packages there. This ensures that the project uses the correct package versions while keeping your existing Python setup and other projects unchanged.

Follow the installation instructions on the website. https://docs.astral.sh/uv/getting-started/installation/

<h2>ffmpeg (required)</h2>

The Python package mediapy uses ffmpeg. 

Check if you have ffmpeg installed by opening a terminal and entering `ffmpeg -version`.
Installation options:
- Follow instructions here: https://www.ffmpeg.org/download.html 
- With Chocolatey on Windows: `choco install ffmpeg`
- On Ubuntu, you can install it using the command `apt install ffmpeg`.

<h2>Git (optional)</h2>

Open a terminal and check if you have `git` installed by entering the command:
```
git version
```

Installation instructions for git: https://git-scm.com/install/ 
You can also download the repository manually. 



<h1>Steps for downloading the folder and getting the Jupyter Notebooks running</h1>

Open a terminal. Navigate to a folder, or create a new folder, where you would like to clone the repository to. 

Clone the repository (or manually download and unzip it), and enter the folder.
```
git clone https://github.com/SE-for-Industrial-Applications-IT-U/mujoco-tutorial.git
cd mujoco-tutorial
```
   
Then synchronize the project with uv to create the project environment and install all required packages.
```
uv sync
```

The tutorials (Jupyter Notebooks) are meant to be completed in this order:
- mujoco-intro.ipynb
- inverse-kinematics.ipynb


<h3>Running the tutorials in VSCode</h3>

Open the entire folder in VSCode, by entering the following command in the terminal (while you are in the `mujoco-tutorial` folder):
```
code .
```
Open the Jupyter Notebook and navigate to `Select Kernel > Python Environments` (button in the upper right corner).
If you have not done this before, you may need to install the suggested extensions for Python and Jupyter.
Select the kernel that belongs to `mujoco-tutorial`. 


<h3>Running Jupyter Notebooks from the terminal</h3>

If for whatever reason you don't want to run the notebooks using VSCode, you can run the Jupyter Notebook in the browser by entering the following command in your terminal: 
```
uv run jupyter lab
```

If it is blocked (e.g., you are on a computer managed by an organization that blocks direct launching of the web browser), run the command `uv run jupyter lab --no-browser` and copy the URL that appears. 