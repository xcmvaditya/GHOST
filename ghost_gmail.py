#!/usr/bin/env python3
# GHOST GMAIL MAKER — by ADITYA
# YouTube: https://www.youtube.com/@geniushacker29
# WhatsApp: https://chat.whatsapp.com/GcDcK5iL4hr2rD0IyI1SDW

import os
import json
import requests
import sys
import time
import random
import string
import webbrowser

# ============================================================
# 🔥 COLORS — Premium Theme
# ============================================================
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"
BG_BLACK = "\033[40m"
BG_CYAN = "\033[46m"
BG_MAGENTA = "\033[45m"

# ============================================================
# 🔥 CONFIG
# ============================================================
BASE_URL = "https://api.mail.tm"
YOUTUBE_URL = "https://www.youtube.com/@geniushacker29"
WHATSAPP_URL = "https://chat.whatsapp.com/GcDcK5iL4hr2rD0IyI1SDW?s=cl&p=a&ilr=4"

# ============================================================

def banner():
    os.system('clear')
    print(f"""
{CYAN}╔══════════════════════════════════════════════════════════════╗
║  {BOLD}{MAGENTA}👻 {CYAN}GHOST GMAIL MAKER {MAGENTA}👻{RESET}{CYAN}                         ║
║  {WHITE}Unlimited Temporary Email Generator — Mail.tm API{RESET}{CYAN}        ║
║  {YELLOW}Developed by: {BOLD}ADITYA{RESET}{CYAN}                              ║
╠══════════════════════════════════════════════════════════════╣
║  {GREEN}📺 YouTube: {YOUTUBE_URL}{RESET}{CYAN}  ║
║  {GREEN}💬 WhatsApp: {WHATSAPP_URL}{RESET}{CYAN}  ║
╚══════════════════════════════════════════════════════════════╝{RESET}
    """)

def print_header(text, color=CYAN):
    print(f"\n{color}╔═══ {BOLD}{text}{RESET}{color} ═══╗{RESET}")
    print(f"{color}║{RESET}")

def print_success(text):
    print(f"{GREEN}✅ {text}{RESET}")

def print_error(text):
    print(f"{RED}❌ {text}{RESET}")

def print_info(text):
    print(f"{BLUE}ℹ️ {text}{RESET}")

def print_warning(text):
    print(f"{YELLOW}⚠️ {text}{RESET}")

def get_domains():
    """Get available domains"""
    try:
        response = requests.get(f"{BASE_URL}/domains", timeout=10)
        if response.status_code == 200:
            data = response.json()
            domains = [d['domain'] for d in data.get('hydra:member', [])]
            return domains
        else:
            print_error(f"Error fetching domains: {response.status_code}")
            return []
    except Exception as e:
        print_error(f"Exception: {e}")
        return []

def create_account(domain):
    """Create a temporary email account"""
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    address = f"{username}@{domain}"
    password = ''.join(random.choices(string.ascii_letters + string.digits, k=12))
    
    try:
        payload = {"address": address, "password": password}
        response = requests.post(
            f"{BASE_URL}/accounts",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=10
        )
        
        if response.status_code == 201:
            data = response.json()
            print_success(f"Account Created!")
            print(f"{CYAN}📧 Email:{RESET} {MAGENTA}{BOLD}{address}{RESET}")
            print(f"{CYAN}🔑 Password:{RESET} {YELLOW}{password}{RESET}")
            return {
                "address": address,
                "password": password,
                "id": data.get('id')
            }
        else:
            print_error(f"Failed to create account: {response.text}")
            return None
    except Exception as e:
        print_error(f"Exception: {e}")
        return None

def get_token(address, password):
    """Get authentication token"""
    try:
        payload = {"address": address, "password": password}
        response = requests.post(
            f"{BASE_URL}/token",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('token')
        else:
            print_error(f"Failed to get token: {response.text}")
            return None
    except Exception as e:
        print_error(f"Exception: {e}")
        return None

def fetch_messages(token):
    """Fetch all messages"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(
            f"{BASE_URL}/messages",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            return data.get('hydra:member', [])
        else:
            print_error(f"Failed to fetch messages: {response.text}")
            return []
    except Exception as e:
        print_error(f"Exception: {e}")
        return []

def fetch_message_content(token, message_id):
    """Fetch full message content"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(
            f"{BASE_URL}/messages/{message_id}",
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except Exception as e:
        print_error(f"Exception: {e}")
        return None

def delete_account(token, account_id):
    """Delete temporary account"""
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.delete(
            f"{BASE_URL}/accounts/{account_id}",
            headers=headers,
            timeout=10
        )
        return response.status_code == 204
    except Exception as e:
        print_error(f"Exception: {e}")
        return False

def monitor_inbox(token, interval=5):
    """Monitor inbox for new messages"""
    last_count = 0
    print(f"\n{BLUE}📡 Monitoring inbox (checking every {interval} seconds)...{RESET}")
    print(f"{YELLOW}Press Ctrl+C to stop{RESET}\n")
    
    try:
        while True:
            messages = fetch_messages(token)
            if len(messages) > last_count:
                new_messages = messages[last_count:]
                for msg in new_messages:
                    print(f"\n{GREEN}📨 NEW MESSAGE!{RESET}")
                    print(f"{CYAN}From:{RESET} {MAGENTA}{msg.get('from', {}).get('address', 'Unknown')}{RESET}")
                    print(f"{CYAN}Subject:{RESET} {YELLOW}{msg.get('subject', 'No Subject')}{RESET}")
                    print(f"{CYAN}Preview:{RESET} {WHITE}{msg.get('intro', '')[:100]}...{RESET}")
                    print("-" * 50)
                last_count = len(messages)
            time.sleep(interval)
    except KeyboardInterrupt:
        print(f"\n{RED}⏹️ Monitoring stopped.{RESET}")

def open_social_links():
    print(f"\n{CYAN}📌 SOCIAL LINKS:{RESET}")
    print(f"  {GREEN}1. YouTube{RESET}")
    print(f"  {BLUE}2. WhatsApp{RESET}")
    print(f"  {RED}3. Back{RESET}")
    choice = input(f"\n{YELLOW}Choose (1-3): {RESET}").strip()
    
    if choice == '1':
        webbrowser.open(YOUTUBE_URL)
        print_success("Opening YouTube...")
    elif choice == '2':
        webbrowser.open(WHATSAPP_URL)
        print_success("Opening WhatsApp...")
    else:
        return

def main():
    banner()
    
    # Step 1: Get domains
    print_info("Fetching available domains...")
    domains = get_domains()
    if not domains:
        print_error("No domains available!")
        return
    
    print(f"{GREEN}✅ Available domains:{RESET} {CYAN}{', '.join(domains[:5])}{RESET}")
    domain = domains[0]
    
    # Step 2: Create account
    print(f"\n{MAGENTA}📝 Creating temporary email account...{RESET}")
    account = create_account(domain)
    if not account:
        return
    
    # Step 3: Get token
    print(f"\n{MAGENTA}🔑 Getting authentication token...{RESET}")
    token = get_token(account['address'], account['password'])
    if not token:
        return
    
    print_success(f"Token: {token[:30]}...")
    
    # Step 4: Menu
    while True:
        print(f"\n{CYAN}╔═══════════════════════════════════════════════════╗")
        print(f"║  {BOLD}{YELLOW}📌 MAIN MENU{RESET}{CYAN}                          ║")
        print(f"╚═══════════════════════════════════════════════════╝{RESET}")
        print(f"  {GREEN}1.{RESET} Check inbox")
        print(f"  {BLUE}2.{RESET} Monitor inbox (realtime)")
        print(f"  {MAGENTA}3.{RESET} Delete account")
        print(f"  {YELLOW}4.{RESET} Social Links")
        print(f"  {RED}5.{RESET} Exit")
        
        choice = input(f"\n{YELLOW}Choose (1-5): {RESET}").strip()
        
        if choice == '1':
            print(f"\n{CYAN}📩 Fetching messages...{RESET}")
            messages = fetch_messages(token)
            if messages:
                print_success(f"Found {len(messages)} messages:")
                for i, msg in enumerate(messages, 1):
                    print(f"\n{YELLOW}{i}.{RESET} {GREEN}From:{RESET} {MAGENTA}{msg.get('from', {}).get('address', 'Unknown')}{RESET}")
                    print(f"   {GREEN}Subject:{RESET} {WHITE}{msg.get('subject', 'No Subject')}{RESET}")
                    print(f"   {GREEN}Preview:{RESET} {CYAN}{msg.get('intro', '')[:80]}...{RESET}")
            else:
                print(f"{YELLOW}📭 No messages found.{RESET}")
                
        elif choice == '2':
            monitor_inbox(token)
            
        elif choice == '3':
            print(f"\n{RED}🗑️ Deleting account...{RESET}")
            if delete_account(token, account['id']):
                print_success("Account deleted successfully!")
                break
            else:
                print_error("Failed to delete account.")
                
        elif choice == '4':
            open_social_links()
            
        elif choice == '5':
            print(f"\n{RED}👋 Exiting...{RESET}")
            break
        else:
            print_error("Invalid choice!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{RED}❌ Interrupted. Exiting...{RESET}")
