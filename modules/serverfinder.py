# modules/finder.py — Ethicalkxm Multitool v4
# pip install pystyle requests pyperclip

import os
import time
import requests
from pystyle import Colorate, Colors

try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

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

def get_invite_link(headers, guild_id):
    try:
        r = requests.get(f"https://discord.com/api/v10/guilds/{guild_id}/channels", headers=headers, timeout=10)
        if r.status_code != 200: return "No access to channels"
        channels = r.json()
        text_channel = next((c for c in channels if c['type'] == 0), None)
        if not text_channel: return "No text channels"

        payload = {"max_age": 0, "max_uses": 0}
        r = requests.post(f"https://discord.com/api/v10/channels/{text_channel['id']}/invites", headers=headers, json=payload, timeout=10)

        if r.status_code == 200: return f"https://discord.gg/{r.json()['code']}"
        elif r.status_code == 403: return "No invite permission"
        else: return f"Error ({r.status_code})"
    except Exception: return "Error generating"

def get_guild_members(headers, guild_id):
    members = []
    last_id = None
    while True:
        url = f"https://discord.com/api/v10/guilds/{guild_id}/members?limit=1000"
        if last_id: url += f"&after={last_id}"
        try:
            r = requests.get(url, headers=headers, timeout=10)
            if r.status_code == 403: return None, "Missing 'Server Members Intent'."
            elif r.status_code != 200: return None, f"API Error ({r.status_code})"
            data = r.json()
            if not data: break
            members.extend(data)
            if len(data) < 1000: break
            last_id = data[-1]['user']['id']
            time.sleep(1)
        except Exception as e: return None, str(e)
    return members, None

def main():
    clear()
    print(Colorate.Color(COLOR, ascii_banner))
    print(Colorate.Color(COLOR, "+-----------------------------------------------------------+\n"))

    if not CLIPBOARD_AVAILABLE:
        print(Colorate.Color(COLOR, "[!] pyperclip is not installed. Clipboard disabled.\n"))

    token = input(Colorate.Color(COLOR, "[?] Enter bot token: ")).strip()
    if not token:
        print(Colorate.Color(COLOR, "[-] Token cannot be empty."))
        return

    headers = {
        "Authorization": f"Bot {token}",
        "User-Agent": "ethicalkxm-finder/1.0"
    }

    print(Colorate.Color(COLOR, "\n[*] Verifying token..."))
    try:
        r = requests.get("https://discord.com/api/v10/users/@me", headers=headers, timeout=10)
    except requests.exceptions.RequestException as e:
        print(Colorate.Color(COLOR, f"[-] Network error: {e}"))
        return

    if r.status_code != 200:
        print(Colorate.Color(COLOR, f"[-] Auth error (HTTP {r.status_code}). Token is invalid."))
        return
    
    bot_info = r.json()
    print(Colorate.Color(COLOR, f"[+] Logged in as: {bot_info.get('username')} (ID: {bot_info.get('id')})"))

    print(Colorate.Color(COLOR, "[*] Fetching servers..."))
    try:
        r = requests.get("https://discord.com/api/v10/users/@me/guilds", headers=headers, timeout=10)
    except requests.exceptions.RequestException as e:
        print(Colorate.Color(COLOR, f"[-] Network error: {e}"))
        return

    if r.status_code != 200:
        print(Colorate.Color(COLOR, f"[-] Failed to fetch servers (HTTP {r.status_code})."))
        return

    guilds = r.json()
    if not guilds:
        print(Colorate.Color(COLOR, "[-] Bot is not in any servers."))
        return

    print(Colorate.Color(COLOR, f"\n[+] Found {len(guilds)} server(s):\n"))
    
    all_invites = []
    
    for i, g in enumerate(guilds):
        name = g.get('name', 'Unknown')
        gid = g.get('id', '0')
        perms = g.get('permissions', '0')
        
        is_admin = (int(perms) & 8) == 8 if perms.isdigit() else False
        perm_str = "ADMIN" if is_admin else str(perms)
        
        print(Colorate.Color(COLOR, f"[{i+1}] Server: {name} (ID: {gid}) | Perms: {perm_str}"))
        
        invite = get_invite_link(headers, gid)
        print(Colorate.Color(COLOR, f"    -> Invite: {invite}"))
        if invite.startswith("https://"):
            all_invites.append(invite)
            
        print(Colorate.Color(COLOR, "    -> Fetching members..."))
        members, err = get_guild_members(headers, gid)
        
        if err:
            print(Colorate.Color(COLOR, f"    -> [!] Error: {err}"))
        else:
            safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '_')).rstrip()
            file_name = f"members_{safe_name}_{gid}.txt"
            
            with open(file_name, "w", encoding="utf-8") as f:
                for m in members:
                    user = m['user']
                    is_bot = user.get('bot', False)
                    f.write(f"{user['username']} (ID: {user['id']}) {'[BOT]' if is_bot else ''}\n")
            
            print(Colorate.Color(COLOR, f"    -> Total members: {len(members)} (Saved to {file_name})"))
            
            preview = [f"@{m['user']['username']}" for m in members[:5]]
            if preview:
                print(Colorate.Color(COLOR, f"    -> Preview: {', '.join(preview)}..."))
                
        print(Colorate.Color(COLOR, "-" * 60))
        time.sleep(1)

    if all_invites and CLIPBOARD_AVAILABLE:
        print(Colorate.Color(COLOR, "\n[?] Do you want to copy all invite links to clipboard? (y/n): "), end="")
        if input().strip().lower() == 'y':
            pyperclip.copy("\n".join(all_invites))
            print(Colorate.Color(COLOR, "[+] All invite links copied to clipboard!"))

    print(Colorate.Color(COLOR, "\n[+] Done. Press Enter to exit."))
    input()

def run():
    try:
        main()
    except KeyboardInterrupt:
        print(Colorate.Color(COLOR, "\n[-] Interrupted by user."))
    except Exception as e:
        print(Colorate.Color(COLOR, f"\n[-] Unexpected error: {e}"))