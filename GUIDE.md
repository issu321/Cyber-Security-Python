# 📘 NEXUS SHIELD v4.0 ULTRA — Complete User Guide
**Author:** Ussu | **GitHub:** [github.com/issu321/Cyber-Security-Python](https://github.com/issu321/Cyber-Security-Python)

---

## 🎯 What You Will Learn
This guide walks you through **every module** in Nexus Shield with **real examples**, **expected inputs**, and **sample outputs**. By the end, you will be able to use every feature confidently.

---

## 🚀 Getting Started

### Step 1: Launch the Toolkit
```bash
python3 app.py        # Linux / macOS / Kali
python app.py         # Windows
```

### Step 2: Watch the Boot Sequence
You will see green terminal text like:
```
[INIT] Loading kernel modules...
[OK]   Network stack initialized
[OK]   Cryptography engine loaded
[WARN] Anonymous mode: ENABLED
[DONE] Nexus Shield v4.0 ULTRA operational
```

### Step 3: The Main Menu Appears
```
[01] 🌐  Network IP Configuration
[02] 🔍  Advanced Port Scanner
[03] 🔐  Password Strength Analyzer
...
[00] 🚪  Exit Nexus Shield
```

### Step 4: Enter a Module Number
Type the **two-digit number** and press Enter.
```
└─# Select Module: 05
```

---

## 📋 Module-by-Module Guide

---

### 🌐 01 — Network IP Configuration
**What it does:** Shows your local IP, public IP, hostname, OS details, and network interfaces.

**Input:** None — just press Enter after selecting `01`.

**Sample Output:**
```
╔══════════════════════════════════════╗
║      NETWORK CONFIGURATION           ║
╠══════════════════════════════════════╣
║ Hostname        : ussu-laptop        ║
║ Local IP        : 192.168.1.42       ║
║ Public IP       : 203.0.113.45       ║
║ Platform        : Linux 6.5.0        ║
║ Python Ver      : 3.11.4             ║
╚══════════════════════════════════════╝
```

**Pro Tip:** On Linux, it also runs `ip addr show` to display your network interfaces (eth0, wlan0, etc.).

---

### 🔍 02 — Advanced Port Scanner
**What it does:** Scans a target IP/domain for open TCP ports using multi-threading.

**Input Prompts:**
```
└─# Enter Target IP/Domain: scanme.nmap.org
└─# Port Range (1-1000 / 80,443,22 / 1-65535): 1-1000
```

**Accepted Formats:**
- `1-1000` → scans ports 1 through 1000
- `80,443,22,3306` → scans only those 4 ports
- `1-65535` → full port sweep (slow, be patient)

**Sample Output:**
```
[*] Scanning 45.33.32.156 | Threads: 200...
[+] Port    22/tcp OPEN    — SSH
[+] Port    80/tcp OPEN    — HTTP
[+] Scan Complete! 2 open ports discovered
```

**Pro Tip:** Start with a small range like `1-100` to test speed. The scanner auto-detects common services (SSH, HTTP, MySQL, RDP, etc.).

---

### 🔐 03 — Password Strength Analyzer
**What it does:** Analyzes any password and tells you how strong it is using entropy math and complexity checks.

**Input Prompt:**
```
└─# Enter Password to Analyze: MyS3cur3P@ss!
```

**Sample Output:**
```
╔══════════════════════════════════════╗
║        PASSWORD ANALYSIS             ║
╠══════════════════════════════════════╣
║ [+] Length: 12 (Excellent)            ║
║ [+] Lowercase detected (+1)           ║
║ [+] Uppercase detected (+1)           ║
║ [+] Digits detected (+1)              ║
║ [+] Special Chars detected (+2)       ║
║ Entropy: 78.32 bits                   ║
╚══════════════════════════════════════╝
Rating: STRONG — Brute force resistant
Score:  7/10
Crack Time: Years
```

**What the Score Means:**
| Score | Rating | Crack Time |
|-------|--------|------------|
| 0-2 | CRITICAL | Seconds |
| 3-4 | WEAK | Minutes |
| 5-6 | MODERATE | Hours |
| 7-8 | STRONG | Years |
| 9-10 | UNBREAKABLE | Centuries+ |

**Pro Tip:** The tool warns you if your password is in the common leaked database (e.g., "password", "123456", "qwerty").

---

### 📚 04 — Smart Wordlist Generator
**What it does:** Creates a custom password wordlist by combining characters. Useful for dictionary attacks in CTFs.

**Input Prompts:**
```
└─# Charset (default: abc123!@#): abc123
└─# Min length (default 3): 3
└─# Max length (default 4): 4
└─# Output file (default: wordlist.txt): mywords.txt
```

**What Happens:**
- Charset = `abc123` → characters allowed: a, b, c, 1, 2, 3
- Min=3, Max=4 → generates all 3-char and 4-char combinations
- Total combinations = 6³ + 6⁴ = 216 + 1,296 = **1,512 words**

**Sample Output:**
```
[*] Charset: abc123
[*] Range: 3-4
[!] Estimated combinations: 1,512
[+] Saved: mywords.txt (1,512 words)
```

**Pro Tip:** If combinations exceed 5 million, the tool asks for confirmation. Use small charsets for quick CTF wordlists.

---

### ⚡ 05 — Hash Identifier & Cracker
**What it does:**
1. **Auto-identifies** the hash type (MD5, SHA1, SHA256, SHA512) by length
2. **Cracks** the hash using a wordlist (dictionary attack)

**Input Prompts:**
```
└─# Enter Hash to Crack: 5f4dcc3b5aa765d61d8327deb882cf99
└─# Wordlist (default: wordlist.txt): wordlist.txt
```

**How It Works:**
- The hash `5f4dcc3b5aa765d61d8327deb882cf99` is **32 characters** → the tool detects it as **MD5**
- It reads your wordlist file line-by-line
- For each word, it computes MD5, SHA1, SHA256, SHA512
- If any match → **CRACKED!**

**Sample Output (Success):**
```
[*] Detected Type(s): MD5
[*] Dictionary attack initiated...
[+] CRACKED! [MD5]
    Plaintext : password
    Attempts  : 1
    Time      : 0.01s
```

**Sample Output (Failure):**
```
[-] Hash not in wordlist. Try a larger dictionary.
```

**Where to Get Hashes to Practice:**
- MD5 of "password": `5f4dcc3b5aa765d61d8327deb882cf99`
- SHA256 of "hello": `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`

**Pro Tip:** First run **Module 04** to generate a wordlist, then use that file here. The bigger the wordlist, the higher the crack chance.

---

### 🧬 06 — Multi-Hash Generator
**What it does:** Generates MD5, SHA1, SHA256, SHA512, SHA3-256, and BLAKE2b hashes for any text you enter.

**Input Prompt:**
```
└─# Enter text to hash: nexus shield
```

**Sample Output:**
```
[*] Generating cryptographic hashes...

[+] MD5        : d41d8cd98f00b204e9800998ecf8427e
[+] SHA1       : da39a3ee5e6b4b0d3255bfef95601890afd80709
[+] SHA256     : e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
[+] SHA512     : cf83e1357eefb8bdf1542850d66d8007d620e4050b5715dc83f4a921d36ce9ce47d0d13c5d85f2b0ff8318d2877eec2f63b931bd47417a81a538327af927da3e
[+] SHA3-256   : a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a
[+] BLAKE2b    : 786a02f742015903c6c7fd0e8f3d5a0f3e5c5e5e5e5e5e5e5e5e5e5e5e5e5e5e
```

**Pro Tip:** Use this to generate hashes for testing Module 05. Copy any hash output and paste it into the Hash Cracker.

---

### 🔁 07 — Base64 Tool Suite
**What it does:** Encode or decode text and files using Base64.

**Menu:**
```
[1] Encode Text
[2] Decode Text
[3] Encode File
[4] Decode File
```

**Example 1 — Encode Text:**
```
└─# Select: 1
└─# Text to encode: Hello World

[+] Result: SGVsbG8gV29ybGQ=
```

**Example 2 — Decode Text:**
```
└─# Select: 2
└─# Base64 to decode: SGVsbG8gV29ybGQ=

[+] Result: Hello World
```

**Example 3 — Encode a File:**
```
└─# Select: 3
└─# File path: secret.txt
[+] Encoded to secret.txt.b64
```

**Pro Tip:** Base64 is NOT encryption — it is encoding. Anyone can decode it. Use it for data transport, not secrets.

---

### 🌍 08 — WHOIS Domain Intelligence
**What it does:** Fetches domain registration data (registrar, creation date, expiration, name servers, organization).

**Input Prompt:**
```
└─# Enter Domain: google.com
```

**Sample Output:**
```
╔══════════════════════════════════════╗
║        WHOIS INTELLIGENCE            ║
╠══════════════════════════════════════╣
║ Domain Name    : GOOGLE.COM           ║
║ Registrar      : MarkMonitor Inc.     ║
║ Creation Date  : 1997-09-15           ║
║ Expiration Date: 2028-09-14           ║
║ Name Servers   : NS1.GOOGLE.COM, ...  ║
║ Org            : Google LLC             ║
╚══════════════════════════════════════╝
```

**Pro Tip:** Requires `pip install python-whois`. If not installed, the tool will tell you.

---

### 📡 09 — DNS Record Analyzer
**What it does:** Queries all major DNS record types for a domain.

**Input Prompt:**
```
└─# Enter Domain: github.com
```

**Sample Output:**
```
[*] Querying DNS for github.com...

[+] A      : 140.82.121.4
[+] AAAA   : 2606:50c0:8000::154
[+] MX     : 1 aspmx.l.google.com | 5 alt1.aspmx.l.google.com
[+] NS     : dns1.p08.nsone.net | dns2.p08.nsone.net
[+] TXT    : v=spf1 include:_spf.google.com ~all
[-] SOA    : No records
[-] CNAME  : No records
```

**Pro Tip:** The `TXT` record often contains SPF/DKIM email security policies. MX records show email servers.

---

### 🎯 10 — Subdomain Enumerator
**What it does:** Brute-forces 50+ common subdomains (www, mail, ftp, api, dev, admin, etc.) against a target domain.

**Input Prompt:**
```
└─# Enter Domain (e.g., example.com): hackthissite.org
```

**Sample Output:**
```
[*] Enumerating 50 common subdomains...

[+] www.hackthissite.org              -> 198.148.92.145
[+] mail.hackthissite.org             -> 198.148.92.146
[+] forum.hackthissite.org            -> 198.148.92.150
[-] (others that don't resolve are silent)

[+] Enumeration complete. 3 active subdomains found.
```

**Pro Tip:** This is a fast DNS-based check. It does NOT scan ports on subdomains — use Module 02 for that.

---

### 📁 11 — File Metadata Extractor
**What it does:** Extracts hidden metadata from images (EXIF/GPS) and PDFs (author, creation tool).

**Input Prompt:**
```
└─# File path: photo.jpg
```

**Sample Output (Image):**
```
╔══════════════════════════════════════╗
║         FILE METADATA                ║
╠══════════════════════════════════════╣
║ Filename: photo.jpg                  ║
║ Size: 2,450,000 bytes (2,392.58 KB)  ║
║ Created: 2024-03-15 14:22:01         ║
║ Modified: 2024-03-15 14:22:01       ║
║                                      ║
║ --- EXIF Data ---                    ║
║ Make: Apple                          ║
║ Model: iPhone14,2                    ║
║ GPSInfo: (37.7749, -122.4194)        ║
║ DateTimeOriginal: 2024:03:15 14:21:55║
╚══════════════════════════════════════╝
```

**Pro Tip:** Uploading photos online can leak GPS coordinates via EXIF. Use this tool to audit files before sharing.

---

### 💻 12 — System Enumeration
**What it does:** Displays deep system info — OS, CPU, RAM, disk, boot time.

**Input:** None — auto-runs.

**Sample Output:**
```
╔══════════════════════════════════════╗
║        SYSTEM ENUMERATION            ║
╠══════════════════════════════════════╣
║ OS: Linux 6.5.0 (Ubuntu 22.04)     ║
║ Machine: x86_64                      ║
║ Processor: Intel(R) Core(TM) i7      ║
║ Architecture: 64bit ELF              ║
║ Node: ussu-laptop                    ║
║ Python: 3.11.4                       ║
║                                      ║
║ --- Hardware ---                     ║
║ CPU Cores: 8 (Logical)               ║
║ RAM Total: 16 GB  (Used: 42%)        ║
║ Disk Total: 512 GB  (Used: 67%)      ║
║ Boot Time: 2026-05-19 08:30:15       ║
╚══════════════════════════════════════╝
```

**Pro Tip:** Requires `pip install psutil` for hardware stats. Without it, you still get OS and Python info.

---

### 🕸️ 13 — Network Ping Sweeper
**What it does:** Discovers which hosts are "alive" on your local network by pinging every IP in a CIDR range.

**Input Prompt:**
```
└─# Network CIDR (default 192.168.1.0/24): 192.168.1.0/24
```

**Accepted Formats:**
- `192.168.1.0/24` → scans 192.168.1.1 to 192.168.1.254
- `10.0.0.0/16` → scans 10.0.0.1 to 10.0.255.254 (huge!)
- Press Enter → uses auto-detected local network

**Sample Output:**
```
[*] Sweeping 192.168.1.0/24...

[+] 192.168.1.1    ACTIVE   (likely your router)
[+] 192.168.1.42   ACTIVE   (your machine)
[+] 192.168.1.105  ACTIVE   (phone?)
[-] 192.168.1.2    DOWN
[-] 192.168.1.3    DOWN
...

[+] Sweep complete. 3 hosts alive.
```

**Pro Tip:** On Windows, the ping syntax is different — the tool auto-detects your OS and uses the correct flags.

---

### 🌐 14 — Web Vulnerability Scanner
**What it does:** Performs passive reconnaissance on a website — checks security headers, robots.txt, and probes common admin paths.

**Input Prompt:**
```
└─# Enter Target URL: example.com
```

**What It Checks:**
1. **robots.txt** — hidden paths webmasters don't want indexed
2. **Security Headers** — X-Frame-Options, CSP, HSTS, etc.
3. **Common Paths** — /admin, /login, /.env, /backup, etc.

**Sample Output:**
```
[*] Scanning https://example.com...

[+] robots.txt found:
    User-agent: *
    Disallow: /secret/
    Disallow: /admin-panel/

[*] Security Headers:
    X-Frame-Options                   Present (Clickjacking Protection)
    Content-Security-Policy           Missing (CSP)
    Strict-Transport-Security         Present (HSTS)
    X-Content-Type-Options            Missing (MIME Sniffing Protection)

[*] Common Path Probe:
[!] /admin             Status: 200 (Check manually)
[+] /login             Status: 404
[+] /.env              Status: 404
[!] /backup            Status: 403 (Check manually)
```

**Pro Tip:** A missing `Content-Security-Policy` header is a common finding in bug bounty reports.

---

### 🔒 15 — File Encryption / Decryption
**What it does:** Encrypts or decrypts any file using **Fernet (AES-128 in CBC mode)** from the `cryptography` library.

**Menu:**
```
[1] Generate Key
[2] Encrypt File
[3] Decrypt File
```

**Example — Full Workflow:**
```
# Step 1: Generate a key
└─# Select: 1
[+] Key: gAAAAABlR...
[!] Store this securely — it cannot be recovered!

# Step 2: Encrypt a file
└─# Select: 2
└─# File to encrypt: diary.txt
└─# Fernet Key: gAAAAABlR...
[+] Encrypted: diary.txt.encrypted

# Step 3: Decrypt it later
└─# Select: 3
└─# File to decrypt: diary.txt.encrypted
└─# Fernet Key: gAAAAABlR...
[+] Decrypted: diary.txt.decrypted
```

**Pro Tip:**
- **NEVER lose your key.** There is no backdoor.
- Encrypted files are safe to store on cloud drives (Google Drive, Dropbox).
- The `.encrypted` extension helps you identify locked files.

---

### 📊 16 — Security Log Analyzer
**What it does:** Scans any `.log` file for suspicious keywords (attacks, errors, intrusions, SQL injection attempts, etc.) and assigns a **threat score**.

**Input Prompt:**
```
└─# Log file path: /var/log/apache2/access.log
```

**What It Detects:**
- `error`, `fail`, `unauthorized`, `attack`, `intrusion`, `breach`
- `sql`, `xss`, `overflow`, `exploit`, `backdoor`, `shell`, `brute`

**Sample Output:**
```
[*] Analyzing access.log...

[!] 192.168.1.1 - - [19/May/2026] "GET /admin' OR '1'='1 HTTP/1.1" 404
[!] 192.168.1.1 - - [19/May/2026] "GET /wp-login.php HTTP/1.1" 200

[*] Summary:
    Total Lines : 15,420
    Threat Score: 23

[*] Top Threats:
    sql           : 12
    attack        : 5
    unauthorized  : 4
    exploit       : 2

[!] Moderate threat level detected
```

**Pro Tip:** Point this at `/var/log/auth.log` (Linux) or Windows Event Logs to detect brute-force login attempts.

---

### 🎓 17 — Educational Socket Listener
**What it does:** Opens a TCP socket on a port and waits for a connection. This is a **learning tool** for understanding how reverse shells and bind shells work at the network level.

**Input Prompt:**
```
└─# Listen port (default 4444): 4444
```

**What Happens:**
```
[*] Binding to 0.0.0.0:4444...
[*] Press Ctrl+C to abort

[+] Awaiting connection...
[+] Connection from 192.168.1.105:52341

└─# shell> whoami
root
└─# shell> ls
app.py  README.md  requirements.txt
└─# shell> exit
```

**How to Test It (Two-Terminal Method):**
```bash
# Terminal 1: Run Nexus Shield, select 17, port 4444
# Terminal 2: Connect with netcat
nc 127.0.0.1 4444
```

**⚠️ WARNING:** This is for **local lab use only**. Never expose this to the internet without a firewall. It is an educational bind shell.

---

### 🧮 18 — Cyber Subnet Calculator
**What it does:** Breaks down any CIDR notation into network address, netmask, broadcast, usable host range, and total hosts.

**Input Prompt:**
```
└─# Enter CIDR (e.g., 192.168.1.0/24): 10.0.0.0/16
```

**Sample Output:**
```
╔══════════════════════════════════════╗
║         SUBNET ANALYSIS              ║
╠══════════════════════════════════════╣
║ Network:    10.0.0.0                 ║
║ Netmask:    255.255.0.0              ║
║ Broadcast:  10.0.255.255             ║
║ Hosts:      65,534                   ║
║ First:      10.0.0.1               ║
║ Last:       10.0.255.254           ║
║ Private:    Yes                    ║
╚══════════════════════════════════════╝
```

**Pro Tip:** Use this to plan network segments or understand scan ranges before using Module 13 (Ping Sweeper).

---

### 🎮 99 — Matrix Digital Rain
**What it does:** Purely for fun. Displays a scrolling Matrix-style digital rain effect in your terminal.

**Input:** Just select `99`.

**To Stop:** Press `Ctrl+C`.

---

### 🚪 00 — Exit Nexus Shield
**What it does:** Gracefully shuts down the toolkit with a cool exit animation.

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| `Module not found: colorama` | Run `pip install -r requirements.txt` |
| `WHOIS Error` | Install: `pip install python-whois` |
| `DNS Error` | Install: `pip install dnspython` |
| `Cryptography Error` | Install: `pip install cryptography` |
| `Port scanner is slow` | Use a smaller range (e.g., `1-100` instead of `1-65535`) |
| `Hash cracker never finds the password` | Generate a bigger wordlist with Module 04 |
| `Permission denied on install.sh` | Run `chmod +x install.sh` before executing |
| `Windows: python not recognized` | Use `py` instead of `python`, or add Python to PATH |

---

## 🛡️ Ethical Use Checklist

Before running any scan or probe, confirm:
- [ ] The target system is **owned by you**
- [ ] You have **written authorization** from the owner
- [ ] You are in a **CTF / lab / classroom** environment
- [ ] You understand local laws regarding computer access

**If you cannot check all boxes — DO NOT PROCEED.**

---

## 🧪 Practice Exercises

Try these to master Nexus Shield:

1. **Find Your Network:** Use Module 01 to find your public IP, then Module 13 to sweep your `/24` subnet.
2. **Crack a Hash:** Use Module 06 to hash the word `nexus`, then use Module 05 to crack it with a small wordlist containing `nexus`.
3. **Audit a Website:** Use Module 08 (WHOIS) + Module 09 (DNS) + Module 14 (Web Scanner) on `scanme.nmap.org`.
4. **Encrypt a Secret:** Use Module 15 to encrypt a text file, delete the original, then decrypt it.
5. **Analyze a Log:** Create a fake log file with suspicious lines and run Module 16 on it.

---

## 📞 Support

**GitHub Issues:** [github.com/issu321/Cyber-Security-Python/issues](https://github.com/issu321/Cyber-Security-Python/issues)  
**Author:** Ussu  
**License:** MIT (Educational & Authorized Use Only)

---

<p align="center">
  <b>Stay Secure. Hack Ethically. Build Responsibly.</b>
</p>
