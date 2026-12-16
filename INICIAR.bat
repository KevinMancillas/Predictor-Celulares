@echo off
cd /d "%~dp0"
python --version >nul 2>&1
if errorlevel 1 (
    echo Python no esta disponible. Usa Anaconda Prompt o instala Python.
    pause
    exit /b 1
)
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo No se pudieron instalar las dependencias. Revisa la conexion.
    pause
    exit /b 1
)
echo Abre http://127.0.0.1:5000 en tu navegador.
python app.py
pause
