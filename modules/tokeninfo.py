import os
import requests
from pystyle import Colorate, Colors

COLOR = Colors.orange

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

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_box(title, lines):
    width = 56
    print(Colorate.Color(COLOR, f"+{'-' * width}+"))
    print(Colorate.Color(COLOR, f"| {title.center(width-2)} |"))
    print(Colorate.Color(COLOR, f"+{'-' * width}+"))
    for line in lines:
        if len(line) > width - 2: line = line[:width - 5] + "..."
        print(Colorate.Color(COLOR, f"| {line:<{width-2}} |"))
    print(Colorate.Color(COLOR, f"+{'-' * width}+"))

def run():
    clear()
    print(Colorate.Color(COLOR, ascii_banner))
    print(Colorate.Color(COLOR, "+-----------------------------------------------------------+\n"))

    token = input(Colorate.Color(COLOR, " discord token: ")).strip()
    if not token:
        return

    headers = {
        "Authorization": token,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    try:
        r = requests.get("https://discord.com/api/v10/users/@me", headers=headers, timeout=5)
        if r.status_code == 200:
            d = r.json()
            nitro = "Yes" if d.get('premium_type', 0) > 0 else "No"
            lines = [
                f"ID:        {d.get('id')}",
                f"Username:  {d.get('username')}#{d.get('discriminator')}",
                f"Email:     {d.get('email', 'None')}",
                f"Phone:     {d.get('phone', 'None')}",
                f"Verified:  {d.get('verified')}",
                f"Nitro:     {nitro}",
            ]
            print_box("TOKEN VALID", lines)
        elif r.status_code == 401:
            print(Colorate.Color(COLOR, " [-] invalid or expired token (401)"))
        else:
            print(Colorate.Color(COLOR, f" [!] API error: {r.status_code}"))
    except Exception:
        print(Colorate.Color(COLOR, " [!] connection error"))