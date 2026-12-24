@echo off
cd /d "%~dp0"
if not exist venv python -m venv venv || goto error
call venv\Scripts\activate.bat
pip install -r requirements.txt pyinstaller || goto error
pyinstaller --noconfirm --onedir --windowed --name ControlTV --icon resources\icon32.ico --hidden-import zeroconf._utils.ipaddress --hidden-import zeroconf._handlers.answers --hidden-import pynput.keyboard._win32 --hidden-import pynput.mouse._win32 main.py || goto error
xcopy /e /i /y resources dist\ControlTV\resources || goto error
copy /y TECLAS.txt dist\ControlTV || goto error
if exist keys\cert.pem xcopy /i /y keys\*.pem dist\ControlTV\keys
echo.
echo Listo: dist\ControlTV\ControlTV.exe
pause
exit /b 0
:error
echo Algo fallo. Copia el mensaje de arriba.
pause
