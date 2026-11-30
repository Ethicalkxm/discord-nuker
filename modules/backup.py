# modules/server_backup.py — Ethicalkxm Multitool v4
# pip install pystyle requests

import os
import json
import time
import base64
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

def safe_api_call(method, url, headers, json_data=None, max_retries=5):
    """Funkcja pomocnicza, która obsługuje błędy 429 i 40333"""
    for attempt in range(max_retries):
        try:
            if method.upper() == "GET":
                r = requests.get(url, headers=headers, timeout=15)
            elif method.upper() == "POST":
                r = requests.post(url, headers=headers, json=json_data, timeout=15)
            else:
                return None

            if r.status_code == 429:
                retry_after = r.json().get("retry_after", 3.0)
                print(Colorate.Color(COLOR, f"\n [~] Rate limit. Czekam {retry_after}s..."))
                time.sleep(retry_after)
                continue
            
            # Błąd Cloudflare (40333)
            if r.status_code == 403 and "40333" in r.text:
                print(Colorate.Color(COLOR, f"\n [!] Cloudflare block (40333). Czekam 5s..."))
                time.sleep(5)
                continue

            return r
        except Exception as e:
            time.sleep(2)
    return None

def run():
    clear()
    print(Colorate.Color(COLOR, ascii_banner))
    print(Colorate.Color(COLOR, "+-----------------------------------------------------------+\n"))
    print(Colorate.Color(COLOR, " [1] Backup Server (Channels, Roles, Emojis)"))
    print(Colorate.Color(COLOR, " [2] Clone Server\n"))
    
    choice = input(Colorate.Color(COLOR, " select > ")).strip()
    
    token = input(Colorate.Color(COLOR, " token (User/Bot): ")).strip()
    if not token or token == "-1": return
    
    is_bot = "." in token
    auth_header = f"Bot {token}" if is_bot else token

    # CZYSTE NAGŁÓWKI - bez udawania przeglądarki, żeby nie wkurzać Cloudflare
    headers = {
        "Authorization": auth_header,
        "Content-Type": "application/json"
    }

    # Walidacja tokena
    print(Colorate.Color(COLOR, "\n [*] Sprawdzam token..."))
    r = safe_api_call("GET", "https://discord.com/api/v10/users/@me", headers)
    if not r or r.status_code == 401:
        print(Colorate.Color(COLOR, " [!] BLAD: Token jest nieprawidlowy lub wygasl."))
        input(Colorate.Color(COLOR, "\n [enter] to return...")); return
    elif r.status_code != 200:
        print(Colorate.Color(COLOR, f" [!] Blad API: {r.status_code}"))
        input(Colorate.Color(COLOR, "\n [enter] to return...")); return
    print(Colorate.Color(COLOR, f" [+] Zalogowano jako: {r.json().get('username')}"))

    # Sprawdzanie serwerów
    print(Colorate.Color(COLOR, "\n [*] Pobieram listę Twoich serwerów..."))
    guilds_req = safe_api_call("GET", "https://discord.com/api/v10/users/@me/guilds", headers)
    if guilds_req and guilds_req.status_code == 200:
        guilds = guilds_req.json()
        print(Colorate.Color(COLOR, f" [+] Znaleziono {len(guilds)} serwerów:"))
        for g in guilds:
            perms = int(g.get('permissions', 0))
            admin_str = " [ADMIN]" if (perms & 8) == 8 else ""
            print(Colorate.Color(COLOR, f"     - {g['name']} (ID: {g['id']}){admin_str}"))
        print(Colorate.Color(COLOR, "\n [*] Skopiuj ID z listy powyżej."))
    else:
        print(Colorate.Color(COLOR, " [!] Nie udało się pobrać listy serwerów."))

    if choice == "1":
        gid = input(Colorate.Color(COLOR, "\n server id to backup: ")).strip()
        print(Colorate.Color(COLOR, "\n [*] Pobieram kanaly..."))
        
        # Próbujemy najpierw jako bot/user (omija błędy serwera)
        r_ch = safe_api_call("GET", f"https://discord.com/api/v10/users/@me/guilds/{gid}/channels", headers)
        if not r_ch or r_ch.status_code != 200:
            # Fallback na standardowy endpoint
            r_ch = safe_api_call("GET", f"https://discord.com/api/v10/guilds/{gid}/channels", headers)

        if not r_ch or r_ch.status_code != 200:
            print(Colorate.Color(COLOR, f" [!] Blad pobierania kanalow: {r_ch.status_code if r_ch else 'Network Error'}"))
            input(Colorate.Color(COLOR, "\n [enter] to return...")); return
            
        print(Colorate.Color(COLOR, " [*] Pobieram role..."))
        r_roles = safe_api_call("GET", f"https://discord.com/api/v10/guilds/{gid}/roles", headers)
        time.sleep(1) # Spowolnienie
        
        print(Colorate.Color(COLOR, " [*] Pobieram emoji..."))
        r_emojis = safe_api_call("GET", f"https://discord.com/api/v10/guilds/{gid}/emojis", headers)
        time.sleep(1) # Spowolnienie
        
        data = {
            "channels": [{"name": c.get('name'), "type": c.get('type'), "parent_id": c.get('parent_id')} for c in r_ch.json() if c['type'] in (0, 2, 4)],
            "roles": [{"name": r.get('name'), "color": r.get('color'), "permissions": r.get('permissions')} for r in r_roles.json() if not r.get('managed') and r.get('name') != '@everyone'] if r_roles and r_roles.status_code == 200 else [],
            "emojis": [{"name": e.get('name'), "url": f"https://cdn.discordapp.com/emojis/{e.get('id')}.{'gif' if e.get('animated') else 'png'}"} for e in r_emojis.json()] if r_emojis and r_emojis.status_code == 200 else []
        }
        
        with open(f"backup_{gid}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print(Colorate.Color(COLOR, f" [+] Zapisano {len(data['channels'])} kanalow, {len(data['roles'])} rol, {len(data['emojis'])} emoji."))
        print(Colorate.Color(COLOR, f" [+] Plik: backup_{gid}.json"))

    elif choice == "2":
        gid = input(Colorate.Color(COLOR, " target server id: ")).strip()
        fname = input(Colorate.Color(COLOR, " backup file (e.g. backup_123.json): ")).strip()
        if not os.path.exists(fname):
            print(Colorate.Color(COLOR, " [!] Plik nie istnieje."))
            input(Colorate.Color(COLOR, "\n [enter] to return...")); return
            
        with open(fname, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        print(Colorate.Color(COLOR, f"\n [*] Klonowanie {len(data.get('roles', []))} rol..."))
        for r in data.get('roles', []):
            payload = {"name": r['name'], "color": r['color'], "permissions": r['permissions']}
            safe_api_call("POST", f"https://discord.com/api/v10/guilds/{gid}/roles", headers, json_data=payload)
            print(Colorate.Color(COLOR, f" [+] Rola: {r['name']}"), end="\r")
            time.sleep(1) # Zwiększone opóźnienie
                
        print(Colorate.Color(COLOR, f"\n\n [*] Klonowanie {len(data.get('channels', []))} kanalow..."))
        
        cat_map = {}
        
        for c in data.get('channels', []):
            if c['type'] == 4:
                payload = {"name": c['name'], "type": 4}
                res = safe_api_call("POST", f"https://discord.com/api/v10/guilds/{gid}/channels", headers, json_data=payload)
                if res and res.status_code == 201:
                    cat_map[c['name']] = res.json().get('id')
                    print(Colorate.Color(COLOR, f" [+] Kategoria: {c['name']}"), end="\r")
                    time.sleep(1)

        for c in data.get('channels', []):
            if c['type'] in (0, 2):
                payload = {"name": c['name'], "type": c['type']}
                if c.get('parent_id') in cat_map:
                    payload['parent_id'] = cat_map[c['parent_id']]
                
                res = safe_api_call("POST", f"https://discord.com/api/v10/guilds/{gid}/channels", headers, json_data=payload)
                if res and res.status_code == 201:
                    print(Colorate.Color(COLOR, f" [+] Kanal: {c['name']}"), end="\r")
                    time.sleep(1)
                
        print(Colorate.Color(COLOR, f"\n\n [*] Klonowanie {len(data.get('emojis', []))} emoji..."))
        for e in data.get('emojis', []):
            try:
                img = requests.get(e['url']).content
                b64 = base64.b64encode(img).decode('utf-8')
                mime = "image/gif" if e['url'].endswith(".gif") else "image/png"
                uri = f"data:{mime};base64,{b64}"
                
                payload = {"name": e['name'], "image": uri}
                res = safe_api_call("POST", f"https://discord.com/api/v10/guilds/{gid}/emojis", headers, json_data=payload)
                if res and res.status_code == 201:
                    print(Colorate.Color(COLOR, f" [+] Emoji: {e['name']}"), end="\r")
                    time.sleep(1)
            except Exception:
                pass
                
        print(Colorate.Color(COLOR, "\n [+] Gotowe."))
        
    input(Colorate.Color(COLOR, "\n [enter] to return..."))