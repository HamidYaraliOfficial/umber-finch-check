@echo off
setlocal EnableExtensions EnableDelayedExpansion
set "SCRIPT_DIR=%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    py -3 "%SCRIPT_DIR%umber_finch_check.py" %*
    exit /b !errorlevel!
)
where python >nul 2>nul
if not errorlevel 1 (
    python "%SCRIPT_DIR%umber_finch_check.py" %*
    exit /b !errorlevel!
)
echo Python 3.9 or newer was not found. Install Python and enable the PATH option.
exit /b 9009
