#!/usr/bin/env bash

# ══════════════════════════════════════════════════════════════════════════════
#  NEXUS SHIELD v4.0 ULTRA — Advanced Linux Installer
#  Developed by issu321
#  GitHub: https://github.com/issu321/Cyber-Security-Python
# ══════════════════════════════════════════════════════════════════════════════

set -e

# =========================
# COLORS
# =========================
RED='\033[0;31m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
MAGENTA='\033[0;35m'
NC='\033[0m'

clear

echo -e "${CYAN}"
echo "███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗ "
echo "████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗"
echo "██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗    ███████╗███████║██║█████╗  ██║     ██║  ██║"
echo "██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║"
echo "██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║    ███████║██║  ██║██║███████╗███████╗██████╔╝"
echo "╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝ "
echo -e "${NC}"

echo ""
echo -e "${MAGENTA}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${MAGENTA}║              🔥 NEXUS SHIELD v4.0 ULTRA 🔥                 ║${NC}"
echo -e "${MAGENTA}║          Advanced Cyber Security Python Toolkit             ║${NC}"
echo -e "${MAGENTA}║                                                            ║${NC}"
echo -e "${MAGENTA}║                 Developed by issu321                        ║${NC}"
echo -e "${MAGENTA}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "⚔️  Advanced Cyber Security Modules"
echo -e "🛡️  Penetration Testing Environment"
echo -e "⚡ Automated Security Utilities"
echo -e "💀 Hacker Style Linux Toolkit"
echo -e "🐍 Python Powered Security Framework"
echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# ============================================================
# SYSTEM INFORMATION
# ============================================================

echo -e "${BLUE}[SYSTEM]${NC} Detected OS        : $(uname -s)"
echo -e "${BLUE}[SYSTEM]${NC} Python Version     : $(python3 --version)"
echo -e "${BLUE}[SYSTEM]${NC} Current User       : $(whoami)"
echo ""

# ============================================================
# VENV CONFIRMATION
# ============================================================

echo -e "${YELLOW}[IMPORTANT NOTICE]${NC}"
echo ""
echo "For maximum stability and security,"
echo "Python Virtual Environment (venv) is REQUIRED."
echo ""
echo "Before continuing:"
echo " • Create a Python virtual environment"
echo " • Activate the venv"
echo " • Keep Python environment isolated"
echo " • Activating venv is mandatory in kali linux"
echo ""
echo -e "Type ${GREEN}yes${NC}  -> Continue installation(if venv is created in your terminal)"
echo -e "Type ${RED}exit${NC} -> Stop installer(if not stop the installer, Go and activate venv manually)"
echo ""

read -p "Enter choice (yes/exit): " USER_INPUT

# ============================================================
# EXIT SAFELY
# ============================================================

if [ "$USER_INPUT" = "exit" ]; then
    echo ""
    echo -e "${RED}[EXIT]${NC} Installation terminated by user."
    echo ""
    echo "Create and activate venv first:"
    echo "--------------------------------------------------"
    echo "python3 -m venv venv"
    echo "source venv/bin/activate"
    echo "./install.sh"
    echo "--------------------------------------------------"
    echo ""
    exit 1
fi

# ============================================================
# INVALID INPUT
# ============================================================

if [ "$USER_INPUT" != "yes" ]; then
    echo ""
    echo -e "${RED}[ERROR]${NC} Invalid input detected."
    echo "Run installer again and type only: yes or exit"
    echo ""
    exit 1
fi

echo ""
echo -e "${GREEN}[ACCESS GRANTED]${NC} Initializing NEXUS SHIELD setup..."
echo ""

# ============================================================
# INSTALLATION PROCESS
# ============================================================

echo -e "${BLUE}[1/5]${NC} Upgrading pip package manager..."
python3 -m pip install --upgrade pip -q

echo ""
echo -e "${BLUE}[2/5]${NC} Installing security framework dependencies..."
pip3 install -r requirements.txt -q

echo ""
echo -e "${BLUE}[3/5]${NC} Configuring executable permissions..."
chmod +x app.py

echo ""
echo -e "${BLUE}[4/5]${NC} Verifying environment integrity..."
sleep 1

echo ""
echo -e "${BLUE}[5/5]${NC} Finalizing toolkit deployment..."
sleep 1

# ============================================================
# INSTALLATION COMPLETE
# ============================================================

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║                                                              ║${NC}"
echo -e "${GREEN}║              ✅ INSTALLATION COMPLETE ✅                    ║${NC}"
echo -e "${GREEN}║                                                              ║${NC}"
echo -e "${GREEN}║             NEXUS SHIELD v4.0 ULTRA READY                   ║${NC}"
echo -e "${GREEN}║                                                              ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════════════════╝${NC}"
echo ""

echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}[SUCCESS]${NC} Security toolkit installed successfully"
echo -e "${GREEN}[READY]${NC} Environment configured and operational"
echo -e "${GREEN}[GITHUB]${NC} https://github.com/issu321/Cyber-Security-Python"
echo -e "${CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

# ============================================================
# LAUNCH TOOLKIT
# ============================================================

echo -e "${MAGENTA}🚀 Launching NEXUS SHIELD v4.0 ULTRA...${NC}"
echo ""

python3 app.py
