:: requirements.bat
@echo off
pip install -r requirements.txt
pytest --version
pytest --help | findstr "env"