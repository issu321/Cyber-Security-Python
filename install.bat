@echo off
chcp 65001 >nul
title Nexus Shield v4.0 ULTRA — Installer
color 0A

echo.
echo     ███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗ 
echo     ████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗
echo     ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗    ███████╗███████║██║█████╗  ██║     ██║  ██║
echo     ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║
echo     ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║    ███████║██║  ██║██║███████╗███████╗██████╔╝
echo     ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝ 
echo.

echo [*] Initializing Nexus Shield Installation...
echo [*] Detected OS: Windows

python --version >nul 2>&1
if errorlevel 1 (
    echo [!] Python not found. Install Python 3.10+ from python.org first.
    pause
    exit /b 1
)

echo [*] Upgrading pip...
python -m pip install --upgrade pip

echo [*] Installing dependencies...
pip install -r requirements.txt

echo.
echo [+] Installation Complete!
echo [+] Run the toolkit with: python app.py
echo [+] GitHub: https://github.com/issu321/Cyber-Security-Python
echo.
pause
