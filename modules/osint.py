import os
import time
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

def run():
    clear()
    print(Colorate.Color(COLOR, ascii_banner))
    print(Colorate.Color(COLOR, "+-----------------------------------------------------------+\n"))
    print(Colorate.Color(COLOR, " [1] Discord ID Lookup"))
    print(Colorate.Color(COLOR, " [2] Message Scraper\n"))
    
    choice = input(Colorate.Color(COLOR, " select > ")).strip()
    token = input(Colorate.Color(COLOR, " token: ")).strip()
    if not token: return
    
    headers = {
        "Authorization": token,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    if choice == "1":
        uid = input(Colorate.Color(COLOR, " target user id: ")).strip()
        print(Colorate.Color(COLOR, "\n [*] fetching user info..."))
        r = requests.get(f"https://discord.com/api/v10/users/{uid}", headers=headers)
        if r.status_code == 200:
            d = r.json()
            ts = ((int(d['id']) >> 22) + 1420070400000) / 1000
            print(Colorate.Color(COLOR, f" [+] Username: {d.get('username')}#{d.get('discriminator')}"))
            print(Colorate.Color(COLOR, f" [+] ID: {d.get('id')}"))
            print(Colorate.Color(COLOR, f" [+] Created: {time.ctime(ts)}"))
        else:
            print(Colorate.Color(COLOR, f" [!] error: {r.status_code}"))

    elif choice == "2":
        cid = input(Colorate.Color(COLOR, " target channel id: ")).strip()
        print(Colorate.Color(COLOR, "\n [*] scraping messages..."))
        r = requests.get(f"https://discord.com/api/v10/channels/{cid}/messages?limit=100", headers=headers)
        if r.status_code == 200:
            msgs = r.json()
            for m in msgs:
                content = m.get('content', '')
                if content:
                    print(Colorate.Color(COLOR, f"[{m['author']['username']}] {content}"))
            print(Colorate.Color(COLOR, f"\n [+] scraped {len(msgs)} messages."))
        else:
            print(Colorate.Color(COLOR, f" [!] error: {r.status_code}"))