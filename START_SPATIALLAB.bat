@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -3 start_local.py
) else (
    where python >nul 2>nul
    if errorlevel 1 (
        echo Python belum tersedia. Buka terminal dan instal Python 3, lalu coba lagi.
        pause
        exit /b 1
    )
    python start_local.py
)
pause
