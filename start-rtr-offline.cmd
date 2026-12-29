@echo off
rem OpenStatera Legal Lab: independent local launcher; no global Python changes.
setlocal
if defined OPENSTATERA_PYTHON (
  "%OPENSTATERA_PYTHON%" "%~dp0offline\launch.py" %*
) else if exist "%USERPROFILE%\.pyenv\pyenv-win\versions\3.12.10\python.exe" (
  "%USERPROFILE%\.pyenv\pyenv-win\versions\3.12.10\python.exe" "%~dp0offline\launch.py" %*
) else (
  py -3.12 "%~dp0offline\launch.py" %*
)
set "RTR_EXIT=%ERRORLEVEL%"
if not "%RTR_EXIT%"=="0" echo Start angehalten. Vorpruefbericht und offline\README.md beachten.
if not defined OPENSTATERA_NO_PAUSE pause
exit /b %RTR_EXIT%
