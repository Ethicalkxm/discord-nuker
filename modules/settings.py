import os
import json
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

CONFIG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")

DEFAULT_CONFIG = {
    "BOT_NAME": "ETHICALKXM",
    "BOT_AVATAR_URL": "https://i.imgur.com/syybvQc.jpeg",
    "SPAM_TEXT": "@everyone ETHICALKXM WAS HERE — {link}",
    "SPAM_LINK": "https://www.tiktok.com/@ethicalkxm",
    "SPAM_IMAGE_URL": "https://i.ibb.co/7t0JxPNg/Untitled.png",
    "CATEGORY_COUNT": 50,
    "CHANNELS_PER_CAT": 50,
    "MAX_CHANNELS_TOTAL": 500,
    "DM_TEXT": "@everyone kxm is here"
}

def load_config():
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_CONFIG, f, indent=4)
        return DEFAULT_CONFIG.copy()
    
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            cfg = json.load(f)
            for k, v in DEFAULT_CONFIG.items():
                if k not in cfg:
                    cfg[k] = v
            return cfg
    except Exception:
        return DEFAULT_CONFIG.copy()

def save_config(cfg):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=4)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def run():
    cfg = load_config()
    
    while True:
        clear()
        print(Colorate.Color(COLOR, ascii_banner))
        
        print(Colorate.Color(COLOR, "+-----------------------------------------------------------+"))
        print(Colorate.Color(COLOR, "|                   S E T T I N G S                         |"))
        print(Colorate.Color(COLOR, "+-----------------------------------------------------------+"))
        print(Colorate.Color(COLOR, f"|  [1] Bot Name       : {cfg['BOT_NAME'][:30]:<30} |"))
        print(Colorate.Color(COLOR, f"|  [2] Bot Avatar URL : {cfg['BOT_AVATAR_URL'][:30]:<30} |"))
        print(Colorate.Color(COLOR, f"|  [3] Spam Text      : {cfg['SPAM_TEXT'][:30]:<30} |"))
        print(Colorate.Color(COLOR, f"|  [4] Spam Link      : {cfg['SPAM_LINK'][:30]:<30} |"))
        print(Colorate.Color(COLOR, f"|  [5] Spam Image URL : {cfg['SPAM_IMAGE_URL'][:30]:<30} |"))
        print(Colorate.Color(COLOR, f"|  [6] Categories     : {str(cfg['CATEGORY_COUNT']):<30} |"))
        print(Colorate.Color(COLOR, f"|  [7] Channels/Cat   : {str(cfg['CHANNELS_PER_CAT']):<30} |"))
        print(Colorate.Color(COLOR, f"|  [8] Max Channels   : {str(cfg['MAX_CHANNELS_TOTAL']):<30} |"))
        print(Colorate.Color(COLOR, f"|  [9] Nuker DM Text  : {cfg['DM_TEXT'][:30]:<30} |"))
        print(Colorate.Color(COLOR, "+-----------------------------------------------------------+"))
        print(Colorate.Color(COLOR, "|  [0] Save & Back                                          |"))
        print(Colorate.Color(COLOR, "+-----------------------------------------------------------+"))
        
        choice = input(Colorate.Color(COLOR, "\n select > ")).strip()
        
        if choice == "0":
            save_config(cfg)
            print(Colorate.Color(COLOR, "\n [+] settings saved."))
            break
            
        try:
            if choice == "1": cfg["BOT_NAME"] = input(" new name: ").strip()
            elif choice == "2": cfg["BOT_AVATAR_URL"] = input(" new avatar url: ").strip()
            elif choice == "3": cfg["SPAM_TEXT"] = input(" new spam text: ").strip()
            elif choice == "4": cfg["SPAM_LINK"] = input(" new spam link: ").strip()
            elif choice == "5": cfg["SPAM_IMAGE_URL"] = input(" new image url: ").strip()
            elif choice == "6": cfg["CATEGORY_COUNT"] = int(input(" categories count: "))
            elif choice == "7": cfg["CHANNELS_PER_CAT"] = int(input(" channels per cat: "))
            elif choice == "8": cfg["MAX_CHANNELS_TOTAL"] = int(input(" max channels total: "))
            elif choice == "9": cfg["DM_TEXT"] = input(" new DM text: ").strip()
        except ValueError:
            print(Colorate.Color(COLOR, " [!] invalid input."))
            os.system('timeout 2 >nul')