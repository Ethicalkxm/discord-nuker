# modules/dm_spammer.py — Ethicalkxm Multitool v4

import os
import time
import requests
from pystyle import Colorate, Colors

COLOR = Colors.orange

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def run():
    clear()
    print(Colorate.Color(COLOR, "+-----------------------------------------------------------+\n"))
    print(Colorate.Color(COLOR, " [ DM SPAMMER MODULE ]\n"))
    
    token = input(Colorate.Color(COLOR, " bot/user token (-1 = back): ")).strip()
    if not token or token == "-1": return

    is_bot = "." in token
    headers = {
        "Authorization": f"Bot {token}" if is_bot else token,
        "Content-Type": "application/json"
    }

    uid = input(Colorate.Color(COLOR, " target user id: ")).strip()
    if not uid: return
    
    msg = input(Colorate.Color(COLOR, " message: ")).strip()
    if not msg: return

    print(Colorate.Color(COLOR, "\n [*] verifying token & opening DM channel..."))
    
    try:
        r = requests.post("https://discord.com/api/v10/users/@me/channels", headers=headers, json={"recipient_id": uid}, timeout=10)
    except Exception as e:
        print(Colorate.Color(COLOR, f" [!] network error: {e}"))
        input(Colorate.Color(COLOR, "\n [enter] to return...")); return

    if r.status_code == 200 or r.status_code == 201:
        cid = r.json().get("id")
        print(Colorate.Color(COLOR, f" [+] channel opened (ID: {cid}). spamming... (Ctrl+C to stop)"))
    else:
        print(Colorate.Color(COLOR, f" [!] failed to open DM. HTTP {r.status_code}: {r.text}"))
        input(Colorate.Color(COLOR, "\n [enter] to return...")); return

    try:
        while True:
            res = requests.post(f"https://discord.com/api/v10/channels/{cid}/messages", headers=headers, json={"content": msg}, timeout=10)
            
            if res.status_code in (200, 201):
                print(Colorate.Color(COLOR, " [+] sent"), end="\r")
                time.sleep(1.5) # Bezpieczne opóźnienie
            
            elif res.status_code == 429:
                retry = res.json().get("retry_after", 2.0)
                print(Colorate.Color(COLOR, f"\n [~] rate limited! waiting {retry}s..."), end="\r")
                time.sleep(retry)
            
            elif res.status_code == 403 and "40333" in res.text:
                # Ochrona Cloudflare
                print(Colorate.Color(COLOR, "\n [!] cloudflare block (40333). waiting 5s..."), end="\r")
                time.sleep(5)
            
            else:
                print(Colorate.Color(COLOR, f"\n [!] error {res.status_code}: {res.text}"), end="\r")
                time.sleep(2)

    except KeyboardInterrupt:
        print(Colorate.Color(COLOR, "\n [!] stopped by user."))
    except Exception as e:
        print(Colorate.Color(COLOR, f"\n [!] fatal error: {e}"))
        
    input(Colorate.Color(COLOR, "\n [enter] to return..."))