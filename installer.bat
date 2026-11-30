@echo off
title KXM Multitool - Installer & Launcher
color 0C
cls

echo.
echo  ██╗  ██╗██╗  ██╗███╗   ███╗    ███╗   ██╗██╗   ██╗██╗  ██╗███████╗██████╗ 
echo  ██║ ██╔╝╚██╗██╔╝████╗ ████║    ████╗  ██║██║   ██║██║ ██╔╝██╔════╝██╔══██╗
echo  █████╔╝  ╚███╔╝ ██╔████╔██║    ██╔██╗ ██║██║   ██║█████╔╝ █████╗  ██████╔╝
echo  ██╔═██╗  ██╔██╗ ██║╚██╔╝██║    ██║╚██╗██║██║   ██║██╔═██╗ ██╔══╝  ██╔══██╗
echo  ██║  ██╗██╔╝ ██╗██║ ╚═╝ ██║    ██║ ╚████║╚██████╔╝██║  ██╗███████╗██║  ██║
echo  ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝    ╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
echo.
echo  [+] Checking Python environment...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo  [!] Python is not installed. Please download it from python.org
    pause
    exit
)

echo  [+] Installing required dependencies...
pip install pystyle requests pyperclip websocket-client pycryptodome pywin32 pyinstaller
echo  [+] Installation complete!
echo  [+] Launching Multitool...
timeout /t 2 >nul
python main.py
pause
