# modules/user_tools.py — Ethicalkxm Multitool v4
# pip install pystyle requests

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
    print(Colorate.Color(COLOR, " [1] Mass DM (Friends)"))
    print(Colorate.Color(COLOR, " [2] Voice Channel Joiner (Spoofer)\n"))
    
    choice = input(Colorate.Color(COLOR, " select > ")).strip()
    token = input(Colorate.Color(COLOR, " token (User/Bot): ")).strip()
    if not token: return
    
    # Wykrywanie czy to bot, czy user
    is_bot = "." in token
    auth_header = f"Bot {token}" if is_bot else token

    headers = {
        "Authorization": auth_header,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    if choice == "1":
        msg = input(Colorate.Color(COLOR, " message: ")).strip()
        print(Colorate.Color(COLOR, "\n [*] fetching friends..."))
        
        if is_bot:
            print(Colorate.Color(COLOR, " [!] Bots cannot fetch friends (only users have friends)."))
            input(Colorate.Color(COLOR, "\n [enter] to return...")); return

        try:
            r = requests.get("https://discord.com/api/v10/users/@me/relationships", headers=headers, timeout=10)
        except Exception as e:
            print(Colorate.Color(COLOR, f" [!] network error: {e}"))
            input(Colorate.Color(COLOR, "\n [enter] to return...")); return
        
        if r.status_code == 200:
            friends = [f['id'] for f in r.json() if f.get('type') == 1]
            if not friends:
                print(Colorate.Color(COLOR, " [!] no friends found."))
                input(Colorate.Color(COLOR, "\n [enter] to return...")); return

            print(Colorate.Color(COLOR, f" [+] found {len(friends)} friends. spamming..."))
            for uid in friends:
                dm = requests.post("https://discord.com/api/v10/users/@me/channels", headers=headers, json={"recipient_id": uid})
                if dm.status_code == 200:
                    requests.post(f"https://discord.com/api/v10/channels/{dm.json()['id']}/messages", headers=headers, json={"content": msg})
                    print(Colorate.Color(COLOR, f" [+] DM'd {uid}"), end="\r")
                    time.sleep(1.5) 
                elif dm.status_code == 429:
                    time.sleep(3)
                else:
                    print(Colorate.Color(COLOR, f" [!] failed {uid} (Status: {dm.status_code})"))
            print(Colorate.Color(COLOR, "\n [+] mass DM finished."))
        else:
            print(Colorate.Color(COLOR, f" [!] error: {r.status_code} - Invalid token?"))
            
        input(Colorate.Color(COLOR, "\n [enter] to return..."))

    elif choice == "2":
        guild_id = input(Colorate.Color(COLOR, " server id: ")).strip()
        channel_id = input(Colorate.Color(COLOR, " voice channel id: ")).strip()
        print(Colorate.Color(COLOR, "\n [*] joining voice channel..."))
        
        payload = {
            "channel_id": channel_id,
            "self_mute": False,
            "self_deaf": False
        }
        
        # Czyste nagłówki dla połączenia głosowego, aby nie wkurzać Cloudflare
        voice_headers = {
            "Authorization": auth_header,
            "Content-Type": "application/json"
        }
        
        try:
            r = requests.patch(f"https://discord.com/api/v10/guilds/{guild_id}/members/@me", headers=voice_headers, json=payload, timeout=10)
            
            if r.status_code == 200:
                print(Colorate.Color(COLOR, f" [+] joined voice channel {channel_id}!"))
                if is_bot:
                    print(Colorate.Color(COLOR, " [!] note: bots cannot hold the voice connection without WebRTC (will disconnect)."))
                else:
                    print(Colorate.Color(COLOR, " [!] note: Discord will kick you after a few seconds if the client doesn't maintain the RTC connection."))
            elif r.status_code == 403 and "40333" in r.text:
                print(Colorate.Color(COLOR, f" [!] Cloudflare block (40333). Proxy/VPN issue or missing permissions?"))
            else:
                print(Colorate.Color(COLOR, f" [!] failed to join. HTTP {r.status_code}: {r.text}"))
        except Exception as e:
            print(Colorate.Color(COLOR, f" [!] network error: {e}"))
            
        input(Colorate.Color(COLOR, "\n [enter] to return..."))