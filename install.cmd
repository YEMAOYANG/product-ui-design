@echo off
setlocal
set "PYTHONUTF8=1"
py.exe -3 -I -c "import sys; sys.exit(sys.version_info < (3,9))" >nul 2>nul
if errorlevel 1 (
  python.exe -B "%~dp0tools\manage.py" install --with-rules
) else (
  py.exe -3 -B "%~dp0tools\manage.py" install --with-rules
)
set "code=%errorlevel%"
if not "%code%"=="0" echo Check the message above. Python 3.9+ is required.
if not defined UI_DESIGN_NO_PAUSE pause
exit /b %code%
