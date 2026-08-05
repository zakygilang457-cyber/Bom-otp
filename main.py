#!/usr/bin/env python3
# main.py - OTP Spammer UI
# Author: GILZZ

import sys
import os
import time
import re
from colorama import Fore, Style, init

from main_engine import run_single_round, run_infinite_loop, run_turbo_mode
from targets import TARGETS

init(autoreset=True)

VERSION = "3.0.0"
AUTHOR = "GILZZ"
selected = 0

menu_items = [
    {"name": "Single Round", "desc": "Kirim semua API sekaligus (CEPAT)", "mode": "single"},
    {"name": "Infinite Loop", "desc": "Kirim berulang setiap 30 detik", "mode": "infinite"},
    {"name": "Turbo Mode", "desc": "100 threads - PALING CEPAT", "mode": "turbo"},
    {"name": "Target List", "desc": "Lihat daftar API aktif", "mode": "list"},
    {"name": "Keluar", "desc": "Tutup aplikasi", "mode": "exit"}
]

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_key():
    """Get keyboard input tanpa enter (Termux)"""
    try:
        import tty, termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
            if ch == '\x1b':
                ch += sys.stdin.read(2)
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    except:
        try:
            import msvcrt
            return msvcrt.getch().decode()
        except:
            return None

def banner():
    total = len(TARGETS)
    print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║                                                                          ║
║  {Fore.GREEN} ██████╗ ██╗██╗     ███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN}██╔════╝ ██║██║     ╚══███╔╝╚══███╔╝{Fore.CYAN}              ║
║  {Fore.GREEN}██║  ███╗██║██║       ███╔╝   ███╔╝ {Fore.CYAN}              ║
║  {Fore.GREEN}██║   ██║██║██║      ███╔╝   ███╔╝  {Fore.CYAN}              ║
║  {Fore.GREEN}╚██████╔╝██║███████╗███████╗███████╗{Fore.CYAN}              ║
║  {Fore.GREEN} ╚═════╝ ╚═╝╚══════╝╚══════╝╚══════╝{Fore.CYAN}              ║
║                                                                          ║
║  {Fore.YELLOW}╔══════════════════════════════════════════════════════════════╗{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}🔥 OTP SPAMMER PREMIUM {Fore.YELLOW}│ {Fore.GREEN}APIs: {total} {Fore.YELLOW}│ {Fore.CYAN}Ver: {VERSION}  {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}║  {Fore.WHITE}👤 Author: {AUTHOR} {Fore.YELLOW}│ {Fore.WHITE}📱 TikTok: @gilzz_    {Fore.YELLOW}║{Fore.CYAN}║
║  {Fore.YELLOW}╚══════════════════════════════════════════════════════════════╝{Fore.CYAN}║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")

def menu():
    global selected
    print(f"""
{Fore.CYAN}┌──────────────────────────────────────────────────────────────┐
│  {Fore.WHITE}📋 MENU UTAMA {Fore.CYAN}│ {Fore.GREEN}{AUTHOR} - OTP Spammer{Fore.CYAN}                         │
├──────────────────────────────────────────────────────────────┤{Style.RESET_ALL}
""")
    for i, item in enumerate(menu_items):
        if i == selected:
            print(f"{Fore.CYAN}│  {Fore.GREEN}▶ {Fore.YELLOW}{item['name']:<16}{Fore.CYAN}─ {Fore.WHITE}{item['desc']:<36}{Fore.CYAN}│{Style.RESET_ALL}")
        else:
            print(f"{Fore.CYAN}│     {Fore.WHITE}{item['name']:<16}{Fore.CYAN}─ {Fore.WHITE}{item['desc']:<36}{Fore.CYAN}│{Style.RESET_ALL}")
    print(f"""
{Fore.CYAN}├──────────────────────────────────────────────────────────────┤
│  {Fore.YELLOW}↑/↓{Fore.CYAN} Navigasi  {Fore.YELLOW}ENTER{Fore.CYAN} Pilih  {Fore.YELLOW}Q{Fore.CYAN} Keluar  {Fore.YELLOW}CTRL+C{Fore.CYAN} Stop  │
└──────────────────────────────────────────────────────────────┘{Style.RESET_ALL}
""")

def show_targets():
    clear()
    print(f"{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗")
    print(f"║  {Fore.WHITE}📱 DAFTAR TARGET API {Fore.CYAN}│ {Fore.GREEN}{AUTHOR} - OTP Spammer{Fore.CYAN}    ║")
    print(f"╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}")
    
    try:
        from targets import TARGETS
        for i, t in enumerate(TARGETS, 1):
            name = t.get('name', 'Unknown')
            post_type = t.get('post_type', 'unknown')
            status = f"{Fore.GREEN}✓{Style.RESET_ALL}" if t.get('success_on') else f"{Fore.YELLOW}?{Style.RESET_ALL}"
            print(f"  {Fore.CYAN}{i:>3}.{Style.RESET_ALL} {Fore.WHITE}{name:<25}{Style.RESET_ALL} {Fore.GREEN}{post_type:<12}{Style.RESET_ALL} {status}")
        print(f"\n{Fore.YELLOW}Total: {len(TARGETS)} API{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}Tekan ENTER untuk kembali...{Style.RESET_ALL}")
    input()

def get_target():
    clear()
    print(f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║  {Fore.WHITE}📱 MASUKKAN NOMOR TARGET{Fore.CYAN}                                  ║
║  {Fore.YELLOW}Contoh: 08123456789 atau 628123456789{Fore.CYAN}                   ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
""")
    return input(f"\n{Fore.GREEN}➜ {Style.RESET_ALL}").strip()

def run_spam(mode):
    """Jalankan spam sesuai mode yang dipilih"""
    
    target = get_target()
    if not target:
        print(f"\n{Fore.RED}✗ Nomor tidak boleh kosong!{Style.RESET_ALL}")
        time.sleep(1)
        return
    
    # Bersihkan nomor
    target = re.sub(r'[^0-9]', '', target)
    if target.startswith('0'):
        target = '62' + target[1:]
    
    # Pilih engine
    if mode == "single":
        engine = run_single_round
        threads = 50
        mode_name = "SINGLE ROUND"
    elif mode == "infinite":
        engine = run_infinite_loop
        threads = 50
        mode_name = "INFINITE LOOP"
    elif mode == "turbo":
        engine = run_turbo_mode
        threads = 100
        mode_name = "TURBO MODE"
    else:
        return
    
    print(f"\n{Fore.YELLOW}⚠️  Menjalankan {mode_name}...{Style.RESET_ALL}")
    print(f"{Fore.CYAN}   Tekan {Fore.RED}CTRL+C{Fore.CYAN} untuk berhenti{Style.RESET_ALL}\n")
    time.sleep(1)
    
    try:
        # Jalankan engine
        result = engine(target=target, threads=threads)
        
        if result:
            print(f"\n{Fore.GREEN}✅ Proses selesai! OTP sudah dikirim ke target{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.YELLOW}⚠️ Proses selesai dengan beberapa kegagalan{Style.RESET_ALL}")
            
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}⚠️ Proses dihentikan user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
    
    print(f"\n{Fore.YELLOW}⏎ Tekan Enter untuk kembali...{Style.RESET_ALL}")
    input()

def main():
    global selected
    
    while True:
        try:
            clear()
            banner()
            menu()
            
            # Cek apakah di Termux
            is_termux = os.path.exists("/data/data/com.termux/files/usr")
            
            if is_termux:
                key = get_key()
                
                if key == '\x1b[A':  # Up arrow
                    selected = (selected - 1) % len(menu_items)
                elif key == '\x1b[B':  # Down arrow
                    selected = (selected + 1) % len(menu_items)
                elif key in ['\r', '\n']:  # Enter
                    choice = menu_items[selected]
                    
                    if choice['mode'] == 'exit':
                        print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                        print(f"{Fore.GREEN}👤 {AUTHOR} - OTP Spammer{Style.RESET_ALL}")
                        sys.exit(0)
                    elif choice['mode'] == 'list':
                        show_targets()
                    else:
                        run_spam(choice['mode'])
                elif key in ['q', 'Q']:
                    print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                    sys.exit(0)
            else:
                # Non-Termux mode (input angka)
                print(f"\n{Fore.YELLOW}ℹ️  Mode keyboard tidak tersedia, gunakan angka{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [1] Single Round (CEPAT){Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [2] Infinite Loop{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [3] Turbo Mode (PALING CEPAT){Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [4] Target List{Style.RESET_ALL}")
                print(f"{Fore.CYAN}   [5] Keluar{Style.RESET_ALL}")
                
                choice = input(f"\n{Fore.WHITE}Pilih (1-5): {Style.RESET_ALL}").strip()
                
                if choice == "5":
                    print(f"\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
                    sys.exit(0)
                elif choice == "4":
                    show_targets()
                elif choice in ["1", "2", "3"]:
                    mode_map = {"1": "single", "2": "infinite", "3": "turbo"}
                    run_spam(mode_map[choice])
                else:
                    print(f"{Fore.RED}✗ Pilihan tidak valid!{Style.RESET_ALL}")
                    time.sleep(1)
                    
        except KeyboardInterrupt:
            print(f"\n\n{Fore.GREEN}✓ Sampai jumpa!{Style.RESET_ALL}")
            sys.exit(0)
        except Exception as e:
            print(f"\n{Fore.RED}✗ Error: {e}{Style.RESET_ALL}")
            time.sleep(1)

if __name__ == "__main__":
    main()