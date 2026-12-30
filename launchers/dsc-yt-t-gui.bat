@echo off
setlocal
set SCRIPT_DIR=%~dp0
set ROOT=%SCRIPT_DIR%..
where pyw >nul 2>nul
if %errorlevel%==0 (
  start "" pyw -3 "%ROOT%\src\dsc_yt_t_gui.py" %*
  exit /b %errorlevel%
)
where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw "%ROOT%\src\dsc_yt_t_gui.py" %*
  exit /b %errorlevel%
)
where python >nul 2>nul
if %errorlevel%==0 (
  python "%ROOT%\src\dsc_yt_t_gui.py" %*
  exit /b %errorlevel%
)
echo Python 3 not found. Install Python 3.9+ from https://www.python.org/downloads/
pause
exit /b 1
