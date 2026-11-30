import os
import sys
import time
import ctypes
import importlib
from pystyle import Colorate, Colors

if os.name == 'nt':
    os.system('chcp 65001 > nul')
    os.system('') 
sys.stdout.reconfigure(encoding='utf-8')
os.system('title multitool by Ethicalkxm')

ascii_banner = r"""
__                                          
                      / /___  ______ ___                           
                     / //_/ |/_/ __ `__ \                          
                    / ,< _>  </ / / / / /                          
       ___         /_/|_/_/|_/_/ /_/_/_/             __            
  ____/ (_)_____________  _________/ /  ____  __  __/ /_____  _____
 / __  / / ___/ ___/ __ \/ ___/ __  /  / __ \/ / / / //_/ _ \/ ___/
/ /_/ / (__  ) /__/ /_/ / /  / /_/ /  / / / / /_/ / ,< /  __/ /    
\__,_/_/____/\___/\____/_/   \__,_/  /_/ /_/\__,_/_/|_|\___/_/     
"""

def blinking():
    for _ in range(3):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Colorate.Color(Colors.orange, ascii_banner))
        time.sleep(0.4)
        os.system('cls' if os.name == 'nt' else 'clear')
        time.sleep(0.4)

nheader = ascii_banner

menu = """
+-----------------------------------------------------------+
|                       T O O L S                           |
+-----------------------------------------------------------+
|                                                           |
|   [1] Token Info          |   [6] OSINT (ID/Msg Scraper)  |
|   [2] Token Grabber       |   [7] Spammer (Webhook/GDM)   |
|   [3] Bot Nuker           |   [8] Raid (MassDM/Voice)     |
|   [4] Server Finder       |   [9] Backup / Cloner         |
|   [5] Account Nuker       |   [0] Settings                |
|                                                           |
+-----------------------------------------------------------+
                +---------------------------------+
                |    github.com/Ethicalkxm        |
                |   tiktok.com/@ethicalkxm        |
                +---------------------------------+
"""                   

MODULES = [
    ("Token Info",    "modules.tokeninfo"),
    ("Token Grabber", "modules.tokengrabber"),
    ("Bot Nuker",     "modules.botnuker"),
    ("Server Finder", "modules.serverfinder"),
    ("Account Nuker", "modules.accountnuker"),
    ("OSINT",         "modules.osint"),
    ("Spammer",       "modules.spammer"),
    ("Raid",          "modules.raid"),
    ("Backup",        "modules.backup"),
    ("Settings",      "modules.settings"),
]

def choice_script(choice):
    if not (1 <= choice <= len(MODULES)): raise ValueError
    display_name, path = MODULES[choice - 1]
    try:
        mod = importlib.import_module(path)
        os.system('cls' if os.name == 'nt' else 'clear')
        mod.run()
        print()
        input(Colorate.Color(Colors.orange, "Press Enter to return..."))
    except Exception as e:
        print(Colorate.Color(Colors.orange, f"\n[!] Error: {e}"))
        time.sleep(2)

def main():  
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Colorate.Color(Colors.orange, nheader))
        print(Colorate.Color(Colors.orange, menu))
        print()
        
        try:
            print(Colorate.Color(Colors.orange, "+==[root@Ethicalkxm]"))
            choice = int(input(Colorate.Color(Colors.orange, "+==> ")))
            if choice == 0: break
            choice_script(choice)
        except ValueError:
            print("\033[38;5;208m[!] >\033[0m Invalid choice \033[38;5;208m< [!]\033[0m")
            time.sleep(2)
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    blinking()
    main()