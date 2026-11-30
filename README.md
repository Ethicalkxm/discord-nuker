<div align="center">

# 🔥 KXM Discord Nuker🔥

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Version](https://img.shields.io/badge/version-4.0-red.svg)]()
[![License](https://img.shields.io/badge/license-MIT-green.svg)]()
[![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)]()

**An advanced console-based toolkit for Discord server management, created by EthicalKXM.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Disclaimer](#-disclaimer)

</div>

---

## 📦 Features (Modules)

The **KXM Multitool** is a comprehensive suite of utilities designed to automate Discord server tasks. Whether you need to back up a server, clone it, extract data, or completely nuke it, this tool has you covered.

- **Bot Nuker:** Rapid channel deletion, role wiping, mass member banning, and spam loops.
- **Finder:** Instantly fetch invite links and export full member lists from any server your bot is in.
- **Server Backup & Clone:** Save your server's structure (roles, channels, emojis) to a JSON file and clone it perfectly to a new server.
- **DM Spammer:** Mass DM friends or specific users (supports both User and Bot tokens).
- **Voice Joiner:** Spoof your presence in voice channels.
- **Webhook & Group DM Spammer:** Extended spam capabilities.

---

## 🚀 Installation

There are two ways to run the KXM Multitool: using the pre-compiled executable or running it from the source code.

### Option 1: Pre-compiled Executable (Recommended for Windows)
1. Go to the **[Releases](https://github.com/YOUR_USERNAME/kxm-multitool/releases)** page.
2. Download the latest `KXM-Multitool.exe`.
3. Double-click the `.exe` file to launch. *(Note: Windows Defender might flag the file as a false positive. Click "More info" and "Run anyway".)*

### Option 2: Run from Source Code
Make sure you have **Python 3.8+** installed on your system.

1. Clone or download this repository.
2. Run the included `installer.bat`.
   - This script will check your Python installation and automatically install all required dependencies.
3. Once the installation finishes, the tool will launch automatically.

**Manual Installation:**
```bash
pip install pystyle requests pyperclip websocket-client
python main.py
