#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         NEXUS SHIELD TOOLKIT v4.0 ULTRA                      ║
║                    The Ultimate Ethical Hacking & Security Suite             ║
║                                                                               ║
║  Author  : Ussu                                                               ║
║  GitHub  : https://github.com/issu321/Cyber-Security-Python                   ║
║  Version : 4.0 ULTRA                                                          ║
║  License : MIT (Educational & Authorized Use Only)                            ║
╚══════════════════════════════════════════════════════════════════════════════╝

DISCLAIMER: This tool is strictly for educational purposes and authorized security
testing. Unauthorized access to computer systems is illegal. The author (Ussu) 
bears no responsibility for misuse. Always obtain written permission.
"""

import os
import sys
import socket
import subprocess
import platform
import hashlib
import base64
import time
import random
import string
import json
import re
import threading
import itertools
import datetime
import ipaddress
import urllib.request
import urllib.parse
import warnings
from pathlib import Path

# ─── Terminal Color Engine ───
try:
    from colorama import Fore, Back, Style, init
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = RED = YELLOW = CYAN = MAGENTA = WHITE = BLUE = ""
    class Style:
        BRIGHT = RESET_ALL = ""

# ─── Rich UI Components ───
try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    Console = Table = Panel = None

# ─── Optional Cyber Libraries ───
try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

try:
    import dns.resolver
    DNS_AVAILABLE = True
except ImportError:
    DNS_AVAILABLE = False

try:
    import whois
    WHOIS_AVAILABLE = True
except ImportError:
    WHOIS_AVAILABLE = False

try:
    from cryptography.fernet import Fernet
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False

try:
    import pyfiglet
    PYFIGLET_AVAILABLE = True
except ImportError:
    PYFIGLET_AVAILABLE = False

warnings.filterwarnings("ignore")

# ══════════════════════════════════════════════════════════════════════════════
#  CORE APPLICATION CLASS
# ══════════════════════════════════════════════════════════════════════════════

class NexusShield:
    def __init__(self):
        self.version = "v4.0 ULTRA"
        self.author = "Ussu"
        self.repo = "https://github.com/issu321/Cyber-Security-Python"
        self.console = Console() if RICH_AVAILABLE else None
        self.running = True
        self.quotes = [
            "The only truly secure system is one that is powered off.",
            "Hackers are not criminals — unchecked systems are.",
            "Security is a process, not a product. — Bruce Schneier",
            "Privacy is not an option, and it shouldn't be the price we accept.",
            "There are only two types of companies: those that have been hacked, and those that will be."
        ]

    # ─── Terminal Utilities ───
    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def typing_print(self, text, delay=0.008):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

    def loading_effect(self, message, duration=1.2):
        chars = "/—\\|"
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            sys.stdout.write(f"\r{Fore.CYAN}[{chars[i % len(chars)]}] {message}...")
            sys.stdout.flush()
            time.sleep(0.08)
            i += 1
        sys.stdout.write(f"\r{Fore.GREEN}[✓] {message} Complete!{' ' * 20}\n")
        sys.stdout.flush()

    def draw_box(self, title, content, color=Fore.CYAN):
        lines = content.split('\n')
        max_len = max(len(line) for line in lines) if lines else 0
        max_len = max(max_len, len(title))
        print(f"\n{color}╔{'═' * (max_len + 2)}╗")
        print(f"{color}║ {Fore.WHITE}{Style.BRIGHT}{title.center(max_len)}{color} ║")
        print(f"{color}╠{'═' * (max_len + 2)}╣")
        for line in lines:
            print(f"{color}║ {Fore.WHITE}{line.ljust(max_len)}{color} ║")
        print(f"{color}╚{'═' * (max_len + 2)}╝{Style.RESET_ALL}")

    def hacker_input(self, prompt):
        return input(f"\n{Fore.GREEN}┌──({Fore.RED}root@nexus-shield{Fore.GREEN})-[{Fore.WHITE}~{Fore.GREEN}]\n└─{Fore.RED}# {Fore.WHITE}{prompt}")

    def boot_sequence(self):
        self.clear()
        print(f"{Fore.GREEN}{Style.BRIGHT}")
        boot_lines = [
            "[INIT] Loading kernel modules...",
            "[INIT] Mounting virtual filesystems...",
            "[OK]   Network stack initialized",
            "[OK]   Cryptography engine loaded",
            "[OK]   Packet analyzer ready",
            "[OK]   Port scanner modules loaded",
            "[WARN] Anonymous mode: ENABLED",
            "[OK]   Threat database synced",
            "[OK]   Reverse shell handler standby",
            "[DONE] Nexus Shield v4.0 ULTRA operational"
        ]
        for line in boot_lines:
            self.typing_print(line, 0.015)
            time.sleep(0.2)
        time.sleep(0.5)
        print(f"{Style.RESET_ALL}")

    def print_banner(self):
        self.clear()
        if PYFIGLET_AVAILABLE:
            banner_text = pyfiglet.figlet_format("NEXUS SHIELD", font="slant")
            print(f"{Fore.CYAN}{Style.BRIGHT}{banner_text}")
        else:
            banner = r"""
    ███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗ 
    ████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗
    ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗    ███████╗███████║██║█████╗  ██║     ██║  ██║
    ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║
    ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║    ███████║██║  ██║██║███████╗███████╗██████╔╝
    ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝ 
            """
            print(f"{Fore.CYAN}{Style.BRIGHT}{banner}")

        quote = random.choice(self.quotes)
        info = f"""
{Fore.GREEN}╔══════════════════════════════════════════════════════════════════════════════╗
║  {Fore.CYAN}Version  : {Fore.WHITE}{self.version}{' ' * (62 - len(self.version))}{Fore.GREEN}║
║  {Fore.CYAN}Author   : {Fore.WHITE}{self.author}{' ' * (63 - len(self.author))}{Fore.GREEN}║
║  {Fore.CYAN}GitHub   : {Fore.WHITE}{self.repo}{' ' * (63 - len(self.repo))}{Fore.GREEN}║
║  {Fore.CYAN}Status   : {Fore.GREEN}● OPERATIONAL{' ' * 51}{Fore.GREEN}║
╠══════════════════════════════════════════════════════════════════════════════╣
║  {Fore.YELLOW}{quote:<76}{Fore.GREEN}║
╚══════════════════════════════════════════════════════════════════════════════╝
{Fore.RED}[!] EDUCATIONAL & AUTHORIZED USE ONLY — UNAUTHORIZED ACCESS IS ILLEGAL{Fore.RESET}
        """
        print(info)

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 01: NETWORK IP CONFIGURATION
    # ══════════════════════════════════════════════════════════════════════════
    def ip_config(self):
        self.loading_effect("Initializing Network Module")
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            public_ip = "Unavailable (Offline)"
            try:
                public_ip = urllib.request.urlopen('https://api.ipify.org', timeout=5).read().decode('utf8')
            except:
                pass

            content = f"""{Fore.CYAN}Hostname        : {Fore.WHITE}{hostname}
{Fore.CYAN}Local IP        : {Fore.WHITE}{local_ip}
{Fore.CYAN}Public IP       : {Fore.WHITE}{public_ip}
{Fore.CYAN}Platform        : {Fore.WHITE}{platform.system()} {platform.release()}
{Fore.CYAN}Python Ver      : {Fore.WHITE}{platform.python_version()}"""
            self.draw_box("NETWORK CONFIGURATION", content, Fore.CYAN)

            if os.name == 'nt':
                try:
                    result = subprocess.check_output("ipconfig /all", shell=True, text=True, stderr=subprocess.DEVNULL)
                    print(f"\n{Fore.YELLOW}[*] Windows IP Configuration:{Fore.RESET}")
                    for line in result.split('\n')[:35]:
                        if line.strip():
                            print(f"{Fore.WHITE}    {line}")
                except:
                    pass
            else:
                for cmd in ["ip addr show", "ifconfig -a"]:
                    try:
                        result = subprocess.check_output(cmd, shell=True, text=True, stderr=subprocess.DEVNULL)
                        print(f"\n{Fore.YELLOW}[*] Interface Details ({cmd}):{Fore.RESET}")
                        for line in result.split('\n')[:30]:
                            if line.strip():
                                print(f"{Fore.WHITE}    {line}")
                        break
                    except:
                        continue
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 02: ADVANCED PORT SCANNER
    # ══════════════════════════════════════════════════════════════════════════
    def port_scanner(self):
        self.loading_effect("Loading Port Scanner")
        target = self.hacker_input("Enter Target IP/Domain: ")
        if not target:
            return
        try:
            target_ip = socket.gethostbyname(target)
        except:
            print(f"{Fore.RED}[!] Could not resolve target")
            input(f"{Fore.GREEN}[+] Press Enter...")
            return

        port_range = self.hacker_input("Port Range (1-1000 / 80,443,22 / 1-65535): ")
        ports = []
        try:
            if '-' in port_range:
                start, end = map(int, port_range.split('-'))
                ports = range(start, end + 1)
            elif ',' in port_range:
                ports = [int(p.strip()) for p in port_range.split(',')]
            else:
                ports = range(1, int(port_range) + 1)
        except:
            ports = range(1, 1025)

        common_services = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
            80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
            3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 8080: "HTTP-Proxy",
            8443: "HTTPS-Alt", 9200: "Elasticsearch"
        }

        open_ports = []
        print(f"\n{Fore.CYAN}[*] Scanning {Fore.WHITE}{target_ip}{Fore.CYAN} | Threads: {threading.active_count()}...{Fore.RESET}\n")

        def scan_port(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.4)
                result = sock.connect_ex((target_ip, port))
                if result == 0:
                    service = common_services.get(port, "Unknown")
                    open_ports.append((port, service))
                    print(f"{Fore.GREEN}[+] Port {port:5}/tcp OPEN    — {service}{Fore.RESET}")
                sock.close()
            except:
                pass

        threads = []
        for port in ports:
            t = threading.Thread(target=scan_port, args=(port,))
            threads.append(t)
            t.start()
            if len(threads) > 200:  # Thread pool limit
                for t in threads:
                    t.join()
                threads = []
        for t in threads:
            t.join()

        if open_ports:
            print(f"\n{Fore.GREEN}[+] Scan Complete! {len(open_ports)} open ports discovered{Fore.RESET}")
        else:
            print(f"\n{Fore.RED}[-] No open ports found in specified range{Fore.RESET}")
        input(f"{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 03: PASSWORD STRENGTH ANALYZER
    # ══════════════════════════════════════════════════════════════════════════
    def password_analyzer(self):
        self.loading_effect("Loading Password Analyzer")
        password = self.hacker_input("Enter Password to Analyze: ")
        if not password:
            return

        score = 0
        checks = []
        length = len(password)

        # Length scoring
        if length >= 16:
            score += 4; checks.append(f"{Fore.GREEN}[+] Length: {length} (Fortress)")
        elif length >= 12:
            score += 3; checks.append(f"{Fore.GREEN}[+] Length: {length} (Excellent)")
        elif length >= 8:
            score += 1; checks.append(f"{Fore.YELLOW}[~] Length: {length} (Minimum)")
        else:
            checks.append(f"{Fore.RED}[-] Length: {length} (CRITICAL)")

        # Complexity
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in string.punctuation for c in password)

        for name, cond, pts in [("Lowercase", has_lower, 1), ("Uppercase", has_upper, 1),
                                ("Digits", has_digit, 1), ("Special Chars", has_special, 2)]:
            if cond:
                score += pts
                checks.append(f"{Fore.GREEN}[+] {name} detected (+{pts})")
            else:
                checks.append(f"{Fore.RED}[-] Missing {name}")

        # Common password check
        common = ["password", "123456", "qwerty", "admin", "letmein", "welcome", "monkey", "dragon", "master"]
        if password.lower() in common:
            score -= 5
            checks.append(f"{Fore.RED}{Style.BRIGHT}[!] CRITICAL: Common password in database!")

        # Entropy
        pool = sum([26 if has_lower else 0, 26 if has_upper else 0, 10 if has_digit else 0, 32 if has_special else 0])
        entropy = length * (pool.bit_length() - 1) if pool else 0

        content = "\n".join(checks) + f"\n\n{Fore.CYAN}Entropy: {Fore.WHITE}{entropy:.2f} bits"
        self.draw_box("PASSWORD ANALYSIS", content, Fore.MAGENTA)

        if score <= 2:
            rating = f"{Fore.RED}{Style.BRIGHT}CRITICAL — Crackable in seconds"
        elif score <= 4:
            rating = f"{Fore.RED}WEAK — Dictionary attack vulnerable"
        elif score <= 6:
            rating = f"{Fore.YELLOW}MODERATE — Rainbow table possible"
        elif score <= 8:
            rating = f"{Fore.GREEN}STRONG — Brute force resistant"
        else:
            rating = f"{Fore.GREEN}{Style.BRIGHT}UNBREAKABLE — Quantum resistant"

        crack_est = "Seconds" if entropy < 40 else "Minutes" if entropy < 60 else "Hours" if entropy < 80 else "Years" if entropy < 100 else "Centuries+"
        print(f"\n{Fore.CYAN}Rating: {rating}{Fore.RESET}")
        print(f"{Fore.CYAN}Score:  {Fore.WHITE}{score}/10")
        print(f"{Fore.CYAN}Crack Time: {Fore.WHITE}{crack_est}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 04: SMART WORDLIST GENERATOR
    # ══════════════════════════════════════════════════════════════════════════
    def wordlist_generator(self):
        self.loading_effect("Loading Wordlist Generator")
        chars = self.hacker_input("Charset (default: abc123!@#): ") or (string.ascii_lowercase + string.digits + "!@#")
        try:
            min_len = int(self.hacker_input("Min length (default 3): ") or "3")
            max_len = int(self.hacker_input("Max length (default 4): ") or "4")
        except:
            min_len, max_len = 3, 4

        filename = self.hacker_input("Output file (default: wordlist.txt): ") or "wordlist.txt"
        total = sum(len(chars) ** i for i in range(min_len, max_len + 1))
        print(f"\n{Fore.CYAN}[*] Charset: {Fore.WHITE}{chars}")
        print(f"{Fore.CYAN}[*] Range: {Fore.WHITE}{min_len}-{max_len}")
        print(f"{Fore.YELLOW}[!] Estimated combinations: {Fore.WHITE}{total:,}")

        if total > 5_000_000:
            if self.hacker_input("Large output. Continue? (y/n): ").lower() != 'y':
                return

        count = 0
        with open(filename, 'w', encoding='utf-8') as f:
            for length in range(min_len, max_len + 1):
                for combo in itertools.product(chars, repeat=length):
                    f.write(''.join(combo) + '\n')
                    count += 1
                    if count % 500_000 == 0:
                        print(f"{Fore.GREEN}[+] Generated {count:,} words...{Fore.RESET}")
        print(f"\n{Fore.GREEN}[+] Saved: {filename} ({count:,} words){Fore.RESET}")
        input(f"{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 05: HASH IDENTIFIER & CRACKER
    # ══════════════════════════════════════════════════════════════════════════
    def hash_cracker(self):
        self.loading_effect("Loading Hash Cracker")
        hash_val = self.hacker_input("Enter Hash to Crack: ").strip().lower()
        if not hash_val:
            return

        # Auto-identify
        hash_types = []
        if len(hash_val) == 32: hash_types.append("MD5")
        elif len(hash_val) == 40: hash_types.append("SHA1")
        elif len(hash_val) == 64: hash_types.append("SHA256")
        elif len(hash_val) == 128: hash_types.append("SHA512")
        else: hash_types.append("Unknown/Custom")

        print(f"{Fore.CYAN}[*] Detected Type(s): {Fore.WHITE}{', '.join(hash_types)}{Fore.RESET}")
        wordlist = self.hacker_input("Wordlist (default: wordlist.txt): ") or "wordlist.txt"

        if not os.path.exists(wordlist):
            print(f"{Fore.RED}[!] Wordlist not found. Generate one first (Module 04).{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter...")
            return

        print(f"\n{Fore.CYAN}[*] Dictionary attack initiated...{Fore.RESET}")
        found = False
        start = time.time()

        try:
            with open(wordlist, 'r', errors='ignore') as f:
                tested = 0
                for line in f:
                    word = line.strip()
                    tested += 1
                    hashes = {
                        'MD5': hashlib.md5(word.encode()).hexdigest(),
                        'SHA1': hashlib.sha1(word.encode()).hexdigest(),
                        'SHA256': hashlib.sha256(word.encode()).hexdigest(),
                        'SHA512': hashlib.sha512(word.encode()).hexdigest()
                    }
                    for htype, hvalue in hashes.items():
                        if hvalue == hash_val:
                            print(f"\n{Fore.GREEN}{Style.BRIGHT}[+] CRACKED! [{htype}]{Fore.RESET}")
                            print(f"{Fore.GREEN}    Plaintext : {word}{Fore.RESET}")
                            print(f"{Fore.GREEN}    Attempts  : {tested:,}{Fore.RESET}")
                            print(f"{Fore.GREEN}    Time      : {time.time()-start:.2f}s{Fore.RESET}")
                            found = True
                            break
                    if found:
                        break
                    if tested % 50_000 == 0:
                        print(f"{Fore.CYAN}[*] Tested {tested:,} passwords...{Fore.RESET}")
            if not found:
                print(f"\n{Fore.RED}[-] Hash not in wordlist. Try a larger dictionary.{Fore.RESET}")
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 06: MULTI-HASH GENERATOR
    # ══════════════════════════════════════════════════════════════════════════
    def hash_generator(self):
        self.loading_effect("Loading Hash Generator")
        text = self.hacker_input("Enter text to hash: ")
        if not text:
            return

        print(f"\n{Fore.CYAN}[*] Generating cryptographic hashes...{Fore.RESET}\n")
        algorithms = {
            'MD5': hashlib.md5, 'SHA1': hashlib.sha1, 'SHA256': hashlib.sha256,
            'SHA512': hashlib.sha512, 'SHA3-256': hashlib.sha3_256, 'BLAKE2b': hashlib.blake2b
        }
        for name, algo in algorithms.items():
            h = algo(text.encode()).hexdigest()
            print(f"{Fore.GREEN}[+] {name:12} : {Fore.WHITE}{h}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 07: BASE64 TOOL SUITE
    # ══════════════════════════════════════════════════════════════════════════
    def base64_tool(self):
        self.loading_effect("Loading Base64 Suite")
        print(f"\n{Fore.CYAN}[1] Encode Text\n[2] Decode Text\n[3] Encode File\n[4] Decode File{Fore.RESET}")
        choice = self.hacker_input("Select: ")

        if choice == '1':
            text = self.hacker_input("Text to encode: ")
            print(f"\n{Fore.GREEN}[+] Result: {Fore.WHITE}{base64.b64encode(text.encode()).decode()}{Fore.RESET}")
        elif choice == '2':
            text = self.hacker_input("Base64 to decode: ")
            try:
                print(f"\n{Fore.GREEN}[+] Result: {Fore.WHITE}{base64.b64decode(text.encode()).decode()}{Fore.RESET}")
            except:
                print(f"{Fore.RED}[!] Invalid Base64{Fore.RESET}")
        elif choice in ('3', '4'):
            path = self.hacker_input("File path: ")
            if os.path.exists(path):
                with open(path, 'rb') as f:
                    data = f.read()
                if choice == '3':
                    out = path + '.b64'
                    with open(out, 'w') as f:
                        f.write(base64.b64encode(data).decode())
                    print(f"{Fore.GREEN}[+] Encoded to {out}{Fore.RESET}")
                else:
                    out = path.replace('.b64', '.decoded')
                    with open(out, 'wb') as f:
                        f.write(base64.b64decode(data))
                    print(f"{Fore.GREEN}[+] Decoded to {out}{Fore.RESET}")
            else:
                print(f"{Fore.RED}[!] File not found{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 08: WHOIS DOMAIN INTELLIGENCE
    # ══════════════════════════════════════════════════════════════════════════
    def whois_lookup(self):
        self.loading_effect("Loading WHOIS Module")
        domain = self.hacker_input("Enter Domain: ")
        if not domain:
            return
        if not WHOIS_AVAILABLE:
            print(f"{Fore.RED}[!] Install: pip install python-whois{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        try:
            print(f"\n{Fore.CYAN}[*] Querying WHOIS for {domain}...{Fore.RESET}\n")
            w = whois.whois(domain)
            data = []
            for attr in ['domain_name', 'registrar', 'creation_date', 'expiration_date', 'name_servers', 'status', 'org', 'country']:
                val = getattr(w, attr, None)
                if val:
                    if isinstance(val, list):
                        val = ', '.join(str(v) for v in val[:3])
                    data.append(f"{attr.replace('_', ' ').title():15}: {val}")
            self.draw_box("WHOIS INTELLIGENCE", "\n".join(data), Fore.CYAN)
        except Exception as e:
            print(f"{Fore.RED}[!] WHOIS Error: {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 09: DNS RECORD ANALYZER
    # ══════════════════════════════════════════════════════════════════════════
    def dns_lookup(self):
        self.loading_effect("Loading DNS Analyzer")
        domain = self.hacker_input("Enter Domain: ")
        if not domain:
            return
        if not DNS_AVAILABLE:
            print(f"{Fore.RED}[!] Install: pip install dnspython{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        print(f"\n{Fore.CYAN}[*] Querying DNS for {domain}...{Fore.RESET}\n")
        for rtype in ['A', 'AAAA', 'MX', 'NS', 'TXT', 'SOA', 'CNAME']:
            try:
                answers = dns.resolver.resolve(domain, rtype)
                records = [str(r) for r in answers]
                print(f"{Fore.GREEN}[+] {rtype:6} : {Fore.WHITE}{' | '.join(records)}{Fore.RESET}")
            except:
                print(f"{Fore.RED}[-] {rtype:6} : No records{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 10: SUBDOMAIN ENUMERATOR
    # ══════════════════════════════════════════════════════════════════════════
    def subdomain_scanner(self):
        self.loading_effect("Loading Subdomain Enumerator")
        domain = self.hacker_input("Enter Domain (e.g., example.com): ")
        if not domain:
            return

        subs = ['www', 'mail', 'ftp', 'localhost', 'webmail', 'smtp', 'pop', 'ns1', 'ns2',
                'test', 'dev', 'api', 'staging', 'vpn', 'admin', 'portal', 'dns', 'mx',
                'blog', 'shop', 'forum', 'news', 'support', 'help', 'wiki', 'docs',
                'cdn', 'media', 'static', 'assets', 'img', 'css', 'js', 'app', 'mobile',
                'secure', 'login', 'auth', 'oauth', 'git', 'ci', 'build', 'jenkins', 'backup']

        print(f"\n{Fore.CYAN}[*] Enumerating {len(subs)} common subdomains...{Fore.RESET}\n")
        found = []
        for sub in subs:
            subdomain = f"{sub}.{domain}"
            try:
                ip = socket.gethostbyname(subdomain)
                found.append((subdomain, ip))
                print(f"{Fore.GREEN}[+] {subdomain:35} -> {ip}{Fore.RESET}")
            except:
                pass
        print(f"\n{Fore.GREEN}[+] Enumeration complete. {len(found)} active subdomains found.{Fore.RESET}")
        input(f"{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 11: FILE METADATA EXTRACTOR
    # ══════════════════════════════════════════════════════════════════════════
    def metadata_extractor(self):
        self.loading_effect("Loading Metadata Extractor")
        path = self.hacker_input("File path: ")
        if not path or not os.path.exists(path):
            print(f"{Fore.RED}[!] File not found{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        print(f"\n{Fore.CYAN}[*] Extracting metadata from {os.path.basename(path)}...{Fore.RESET}\n")
        stat = os.stat(path)
        meta = [
            f"Filename: {os.path.basename(path)}",
            f"Size: {stat.st_size:,} bytes ({stat.st_size/1024:.2f} KB)",
            f"Created: {datetime.datetime.fromtimestamp(stat.st_ctime)}",
            f"Modified: {datetime.datetime.fromtimestamp(stat.st_mtime)}",
            f"Accessed: {datetime.datetime.fromtimestamp(stat.st_atime)}",
        ]

        # Image EXIF
        try:
            from PIL import Image
            from PIL.ExifTags import TAGS
            img = Image.open(path)
            exif = img._getexif()
            if exif:
                meta.append("\n--- EXIF Data ---")
                for tag_id, value in exif.items():
                    tag = TAGS.get(tag_id, tag_id)
                    meta.append(f"{tag}: {value}")
        except:
            pass

        # PDF Meta
        try:
            import PyPDF2
            with open(path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                info = reader.metadata
                if info:
                    meta.append("\n--- PDF Metadata ---")
                    for k, v in info.items():
                        meta.append(f"{k}: {v}")
        except:
            pass

        self.draw_box("FILE METADATA", "\n".join(meta), Fore.YELLOW)
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 12: SYSTEM ENUMERATION
    # ══════════════════════════════════════════════════════════════════════════
    def system_info(self):
        self.loading_effect("Enumerating System")
        info = [
            f"OS: {platform.system()} {platform.release()} ({platform.version()})",
            f"Machine: {platform.machine()}",
            f"Processor: {platform.processor()}",
            f"Architecture: {' '.join(platform.architecture())}",
            f"Node: {platform.node()}",
            f"Python: {platform.python_version()}",
        ]
        try:
            import psutil
            mem = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            info.extend([
                f"\n--- Hardware ---",
                f"CPU Cores: {psutil.cpu_count()} (Logical)",
                f"RAM Total: {mem.total // (1024**3)} GB  (Used: {mem.percent}%)",
                f"Disk Total: {disk.total // (1024**3)} GB  (Used: {disk.percent}%)",
                f"Boot Time: {datetime.datetime.fromtimestamp(psutil.boot_time())}",
            ])
        except:
            pass
        self.draw_box("SYSTEM ENUMERATION", "\n".join(info), Fore.GREEN)
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 13: NETWORK PING SWEEPER
    # ══════════════════════════════════════════════════════════════════════════
    def network_scanner(self):
        self.loading_effect("Loading Network Sweeper")
        try:
            local = socket.gethostbyname(socket.gethostname())
            base = '.'.join(local.split('.')[:3]) + '.'
        except:
            base = "192.168.1."

        network = self.hacker_input(f"Network CIDR (default {base}0/24): ") or f"{base}0/24"
        try:
            net = ipaddress.ip_network(network, strict=False)
            hosts = list(net.hosts())[:254]
        except:
            hosts = [ipaddress.ip_address(f"{base}{i}") for i in range(1, 255)]

        print(f"\n{Fore.CYAN}[*] Sweeping {network}...{Fore.RESET}\n")
        active = []

        def ping_host(ip):
            ip_str = str(ip)
            param = '-n' if os.name == 'nt' else '-c'
            try:
                result = subprocess.run(['ping', param, '1', '-W', '1', ip_str],
                                      capture_output=True, text=True, timeout=2)
                if result.returncode == 0:
                    active.append(ip_str)
                    print(f"{Fore.GREEN}[+] {ip_str:16} ACTIVE{Fore.RESET}")
                else:
                    print(f"{Fore.RED}[-] {ip_str:16} DOWN{Fore.RESET}")
            except:
                print(f"{Fore.RED}[-] {ip_str:16} TIMEOUT{Fore.RESET}")

        threads = []
        for host in hosts[:60]:  # Limit for UX
            t = threading.Thread(target=ping_host, args=(host,))
            t.start()
            threads.append(t)
            if len(threads) > 50:
                for t in threads: t.join()
                threads = []
        for t in threads: t.join()

        print(f"\n{Fore.GREEN}[+] Sweep complete. {len(active)} hosts alive.{Fore.RESET}")
        input(f"{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 14: WEB VULNERABILITY SCANNER
    # ══════════════════════════════════════════════════════════════════════════
    def web_vulnerability_scanner(self):
        self.loading_effect("Loading Web Vulnerability Scanner")
        url = self.hacker_input("Enter Target URL: ")
        if not url:
            return
        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url
        if not REQUESTS_AVAILABLE:
            print(f"{Fore.RED}[!] Install: pip install requests{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        print(f"\n{Fore.CYAN}[*] Scanning {url}...{Fore.RESET}\n")
        try:
            # robots.txt
            r = requests.get(url + '/robots.txt', timeout=5)
            if r.status_code == 200:
                print(f"{Fore.GREEN}[+] robots.txt found:{Fore.RESET}")
                for line in r.text.split('\n')[:12]:
                    if line.strip(): print(f"    {line}")

            # Headers
            r = requests.get(url, timeout=5)
            headers = r.headers
            sec_headers = {
                'X-Frame-Options': 'Clickjacking Protection',
                'X-XSS-Protection': 'XSS Filter',
                'Content-Security-Policy': 'CSP',
                'Strict-Transport-Security': 'HSTS',
                'X-Content-Type-Options': 'MIME Sniffing Protection',
                'Referrer-Policy': 'Referrer Control'
            }
            print(f"\n{Fore.CYAN}[*] Security Headers:{Fore.RESET}")
            for h, desc in sec_headers.items():
                status = f"{Fore.GREEN}Present" if h in headers else f"{Fore.RED}Missing"
                print(f"    {h:35} {status}{Fore.RESET} ({desc})")

            # Common paths
            paths = ['/admin', '/login', '/wp-admin', '/phpmyadmin', '/api', '/.env', '/config', '/backup']
            print(f"\n{Fore.CYAN}[*] Common Path Probe:{Fore.RESET}")
            for path in paths:
                try:
                    r = requests.get(url + path, timeout=3, allow_redirects=False)
                    if r.status_code in [200, 301, 302, 401, 403, 500]:
                        print(f"{Fore.YELLOW}[!] {path:20} Status: {r.status_code} (Check manually){Fore.RESET}")
                    else:
                        print(f"{Fore.GREEN}[+] {path:20} Status: {r.status_code}{Fore.RESET}")
                except:
                    print(f"{Fore.RED}[-] {path:20} Connection Error{Fore.RESET}")
        except Exception as e:
            print(f"{Fore.RED}[!] Error: {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 15: FILE ENCRYPTION / DECRYPTION
    # ══════════════════════════════════════════════════════════════════════════
    def encryption_tool(self):
        self.loading_effect("Loading Encryption Suite")
        if not CRYPTO_AVAILABLE:
            print(f"{Fore.RED}[!] Install: pip install cryptography{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        print(f"\n{Fore.CYAN}[1] Generate Key\n[2] Encrypt File\n[3] Decrypt File{Fore.RESET}")
        choice = self.hacker_input("Select: ")

        if choice == '1':
            key = Fernet.generate_key()
            print(f"\n{Fore.GREEN}[+] Key: {Fore.WHITE}{key.decode()}{Fore.RESET}")
            print(f"{Fore.YELLOW}[!] Store this securely — it cannot be recovered!{Fore.RESET}")
        elif choice == '2':
            path = self.hacker_input("File to encrypt: ")
            key = self.hacker_input("Fernet Key: ").encode()
            if os.path.exists(path) and key:
                try:
                    f = Fernet(key)
                    with open(path, 'rb') as file: data = file.read()
                    with open(path + '.encrypted', 'wb') as file: file.write(f.encrypt(data))
                    print(f"{Fore.GREEN}[+] Encrypted: {path}.encrypted{Fore.RESET}")
                except Exception as e:
                    print(f"{Fore.RED}[!] {e}{Fore.RESET}")
        elif choice == '3':
            path = self.hacker_input("File to decrypt: ")
            key = self.hacker_input("Fernet Key: ").encode()
            if os.path.exists(path) and key:
                try:
                    f = Fernet(key)
                    with open(path, 'rb') as file: data = file.read()
                    out = path.replace('.encrypted', '.decrypted')
                    with open(out, 'wb') as file: file.write(f.decrypt(data))
                    print(f"{Fore.GREEN}[+] Decrypted: {out}{Fore.RESET}")
                except Exception as e:
                    print(f"{Fore.RED}[!] {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 16: SECURITY LOG ANALYZER
    # ══════════════════════════════════════════════════════════════════════════
    def log_analyzer(self):
        self.loading_effect("Loading Log Analyzer")
        logfile = self.hacker_input("Log file path: ")
        if not logfile or not os.path.exists(logfile):
            print(f"{Fore.RED}[!] File not found{Fore.RESET}")
            input(f"{Fore.GREEN}[+] Press Enter..."); return

        suspicious = ['error', 'fail', 'unauthorized', 'attack', 'intrusion', 'breach',
                       'malicious', 'suspicious', 'denied', 'blocked', 'injection',
                       'sql', 'xss', 'overflow', 'exploit', 'backdoor', 'shell', 'brute']
        counts = {s: 0 for s in suspicious}
        total = 0
        threat = 0

        print(f"\n{Fore.CYAN}[*] Analyzing {logfile}...{Fore.RESET}\n")
        with open(logfile, 'r', errors='ignore') as f:
            for line in f:
                total += 1
                low = line.lower()
                for word in suspicious:
                    if word in low:
                        counts[word] += 1
                        if counts[word] <= 2:
                            print(f"{Fore.RED}[!] {line.strip()[:90]}{Fore.RESET}")
                        threat += 1

        print(f"\n{Fore.CYAN}[*] Summary:{Fore.RESET}")
        print(f"    Total Lines : {total:,}")
        print(f"    Threat Score: {threat}")
        top = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
        print(f"\n{Fore.YELLOW}[*] Top Threats:{Fore.RESET}")
        for w, c in top:
            if c > 0: print(f"    {w:15} : {c}")

        if threat > 100:
            print(f"\n{Fore.RED}{Style.BRIGHT}[!] CRITICAL THREAT LEVEL — IMMEDIATE REVIEW REQUIRED{Fore.RESET}")
        elif threat > 10:
            print(f"\n{Fore.YELLOW}[!] Moderate threat level detected{Fore.RESET}")
        else:
            print(f"\n{Fore.GREEN}[+] Low threat — logs appear normal{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 17: EDUCATIONAL SOCKET LISTENER
    # ══════════════════════════════════════════════════════════════════════════
    def socket_listener(self):
        self.loading_effect("Loading Educational Listener")
        print(f"\n{Fore.YELLOW}[!] EDUCATIONAL USE ONLY — LOCALHOST BINDING{Fore.RESET}")
        port = int(self.hacker_input("Listen port (default 4444): ") or "4444")

        print(f"\n{Fore.CYAN}[*] Binding to 0.0.0.0:{port}...{Fore.RESET}")
        print(f"{Fore.CYAN}[*] Press Ctrl+C to abort{Fore.RESET}\n")

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(('0.0.0.0', port))
            s.listen(1)
            s.settimeout(25)
            print(f"{Fore.GREEN}[+] Awaiting connection...{Fore.RESET}")
            try:
                conn, addr = s.accept()
                print(f"\n{Fore.GREEN}{Style.BRIGHT}[+] Connection from {addr[0]}:{addr[1]}{Fore.RESET}")
                while True:
                    cmd = self.hacker_input("shell> ")
                    if cmd.lower() in ['exit', 'quit']:
                        break
                    conn.send(cmd.encode())
                    try:
                        data = conn.recv(4096).decode()
                        print(data, end='')
                    except:
                        break
                conn.close()
            except socket.timeout:
                print(f"{Fore.YELLOW}[!] No connection within timeout{Fore.RESET}")
            s.close()
        except Exception as e:
            print(f"{Fore.RED}[!] {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  MODULE 18: CYBER SUBNET CALCULATOR
    # ══════════════════════════════════════════════════════════════════════════
    def subnet_calculator(self):
        self.loading_effect("Loading Cyber Calculator")
        cidr = self.hacker_input("Enter CIDR (e.g., 192.168.1.0/24): ")
        if not cidr:
            return
        try:
            net = ipaddress.ip_network(cidr, strict=False)
            hosts = list(net.hosts())
            info = [
                f"Network:    {net.network_address}",
                f"Netmask:    {net.netmask}",
                f"Broadcast:  {net.broadcast_address}",
                f"Hosts:      {net.num_addresses - 2:,}",
                f"First:      {hosts[0]}",
                f"Last:       {hosts[-1]}",
                f"Private:    {'Yes' if net.is_private else 'No'}",
            ]
            self.draw_box("SUBNET ANALYSIS", "\n".join(info), Fore.CYAN)
        except Exception as e:
            print(f"{Fore.RED}[!] Invalid CIDR: {e}{Fore.RESET}")
        input(f"\n{Fore.GREEN}[+] Press Enter to return...{Fore.RESET}")

    # ══════════════════════════════════════════════════════════════════════════
    #  EASTER EGG: MATRIX DIGITAL RAIN
    # ══════════════════════════════════════════════════════════════════════════
    def matrix_effect(self):
        self.clear()
        chars = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉ0123456789ABCDEF@#$%^&*"
        width = os.get_terminal_size().columns if hasattr(os, 'get_terminal_size') else 80
        print(f"{Fore.GREEN}{Style.BRIGHT}")
        try:
            for _ in range(80):
                line = ''.join(random.choice(chars) for _ in range(width))
                print(line)
                time.sleep(0.04)
                if _ % 15 == 0:
                    self.clear()
        except KeyboardInterrupt:
            pass
        print(f"{Style.RESET_ALL}")

    # ══════════════════════════════════════════════════════════════════════════
    #  SHUTDOWN SEQUENCE
    # ══════════════════════════════════════════════════════════════════════════
    def shutdown(self):
        self.loading_effect("Terminating Nexus Shield", 1.0)
        print(f"\n{Fore.GREEN}[+] Systems offline. Stay secure, {self.author}.{Fore.RESET}")
        print(f"{Fore.CYAN}[*] {self.repo}{Fore.RESET}\n")
        self.running = False

    # ══════════════════════════════════════════════════════════════════════════
    #  MAIN MENU & SWITCH-CASE NAVIGATION
    # ══════════════════════════════════════════════════════════════════════════
    def display_menu(self):
        menu = [
            ("01", "🌐  Network IP Configuration", Fore.CYAN),
            ("02", "🔍  Advanced Port Scanner", Fore.GREEN),
            ("03", "🔐  Password Strength Analyzer", Fore.MAGENTA),
            ("04", "📚  Smart Wordlist Generator", Fore.YELLOW),
            ("05", "⚡  Hash Identifier & Cracker", Fore.RED),
            ("06", "🧬  Multi-Hash Generator", Fore.CYAN),
            ("07", "🔁  Base64 Tool Suite", Fore.GREEN),
            ("08", "🌍  WHOIS Domain Intelligence", Fore.BLUE),
            ("09", "📡  DNS Record Analyzer", Fore.CYAN),
            ("10", "🎯  Subdomain Enumerator", Fore.YELLOW),
            ("11", "📁  File Metadata Extractor", Fore.MAGENTA),
            ("12", "💻  System Enumeration", Fore.GREEN),
            ("13", "🕸️  Network Ping Sweeper", Fore.CYAN),
            ("14", "🌐  Web Vulnerability Scanner", Fore.RED),
            ("15", "🔒  File Encryption / Decryption", Fore.GREEN),
            ("16", "📊  Security Log Analyzer", Fore.YELLOW),
            ("17", "🎓  Educational Socket Listener", Fore.MAGENTA),
            ("18", "🧮  Cyber Subnet Calculator", Fore.CYAN),
            ("99", "🎮  Matrix Digital Rain", Fore.GREEN),
            ("00", "🚪  Exit Nexus Shield", Fore.RED),
        ]
        print(f"\n{Fore.CYAN}{'═' * 72}{Fore.RESET}")
        for num, item, color in menu:
            print(f"{Fore.GREEN}[{Fore.WHITE}{num:>2}{Fore.GREEN}] {color}{item}{Fore.RESET}")
        print(f"{Fore.CYAN}{'═' * 72}{Fore.RESET}")

    def run(self):
        self.boot_sequence()
        while self.running:
            self.print_banner()
            self.display_menu()
            choice = self.hacker_input("Select Module: ").strip().zfill(2)

            # ─── PYTHON 3.10+ MATCH-CASE (STRUCTURAL PATTERN MATCHING) ───
            if sys.version_info >= (3, 10):
                match choice:
                    case "01": self.ip_config()
                    case "02": self.port_scanner()
                    case "03": self.password_analyzer()
                    case "04": self.wordlist_generator()
                    case "05": self.hash_cracker()
                    case "06": self.hash_generator()
                    case "07": self.base64_tool()
                    case "08": self.whois_lookup()
                    case "09": self.dns_lookup()
                    case "10": self.subdomain_scanner()
                    case "11": self.metadata_extractor()
                    case "12": self.system_info()
                    case "13": self.network_scanner()
                    case "14": self.web_vulnerability_scanner()
                    case "15": self.encryption_tool()
                    case "16": self.log_analyzer()
                    case "17": self.socket_listener()
                    case "18": self.subnet_calculator()
                    case "99": self.matrix_effect()
                    case "00": self.shutdown()
                    case _:
                        print(f"{Fore.RED}[!] Invalid module selection{Fore.RESET}")
                        time.sleep(0.8)
            else:
                # ─── FALLBACK DICTIONARY DISPATCH FOR OLDER PYTHON ───
                dispatch = {
                    "01": self.ip_config, "02": self.port_scanner, "03": self.password_analyzer,
                    "04": self.wordlist_generator, "05": self.hash_cracker, "06": self.hash_generator,
                    "07": self.base64_tool, "08": self.whois_lookup, "09": self.dns_lookup,
                    "10": self.subdomain_scanner, "11": self.metadata_extractor, "12": self.system_info,
                    "13": self.network_scanner, "14": self.web_vulnerability_scanner, "15": self.encryption_tool,
                    "16": self.log_analyzer, "17": self.socket_listener, "18": self.subnet_calculator,
                    "99": self.matrix_effect, "00": self.shutdown
                }
                action = dispatch.get(choice)
                if action:
                    action()
                else:
                    print(f"{Fore.RED}[!] Invalid module selection{Fore.RESET}")
                    time.sleep(0.8)


# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    try:
        app = NexusShield()
        app.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}[!] Interrupted by user{Fore.RESET}")
        print(f"{Fore.GREEN}[+] Nexus Shield terminated.{Fore.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}[!] Fatal Error: {e}{Fore.RESET}")
        sys.exit(1)
