

- pip install virtualenv
- pip3 install virtualenv (Mac)
- python3 -m pip install virtualenv
- py -m pip install virtualenv
> Run this once to install systemwide

2. create the virtual Environment
> This is done at the root of the project folder
> This is preferrably done before creating any other project files
- py -m venv venv
python3 -m venv venv
> create a folder with local python installation files (every new folder)

3. Activating the Environment
> This allows the terminal to access and execute python via the virtual environment instead of the system installation
- source venv/bin/activate (Macos and Linux)
- source venv/Script/activate (windows)