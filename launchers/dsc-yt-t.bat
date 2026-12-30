@echo off
setlocal
set SCRIPT_DIR=%~dp0
set ROOT=%SCRIPT_DIR%..
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 "%ROOT%\src\dsc_yt_t.py" %*
  exit /b %errorlevel%
)
where python >nul 2>nul
if %errorlevel%==0 (
  python "%ROOT%\src\dsc_yt_t.py" %*
  exit /b %errorlevel%
)
echo Python 3 not found. Install Python 3.9+ from https://www.python.org/downloads/
exit /b 1
