#!/usr/bin/env bash
# ══════════════════════════════════════════════════════════════════════════════
#  NEXUS SHIELD v4.0 ULTRA — Installation Script
#  Author: Ussu | https://github.com/issu321/Cyber-Security-Python
# ══════════════════════════════════════════════════════════════════════════════

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${CYAN}"
echo "    ███╗   ██╗███████╗██╗  ██╗██╗   ██╗███████╗    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗ "
echo "    ████╗  ██║██╔════╝╚██╗██╔╝██║   ██║██╔════╝    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗"
echo "    ██╔██╗ ██║█████╗   ╚███╔╝ ██║   ██║███████╗    ███████╗███████║██║█████╗  ██║     ██║  ██║"
echo "    ██║╚██╗██║██╔══╝   ██╔██╗ ██║   ██║╚════██║    ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║"
echo "    ██║ ╚████║███████╗██╔╝ ██╗╚██████╔╝███████║    ███████║██║  ██║██║███████╗███████╗██████╔╝"
echo "    ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝    ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝ "
echo "Note You have to be Installed Python3 and pip3 to run this toolkit and also keep python environment clean and isolated for this toolkit to avoid any dependency conflicts with other projects, Internet connection is required to install dependencies and run the toolkit, If you have any issues or questions, please refer to the GitHub repository or contact the author."
echo -e "${NC}"

echo -e "${CYAN}[*] Initializing Nexus Shield Installation...${NC}"
echo -e "${CYAN}[*] Detected OS: $(uname -s)${NC}"

echo -e "${CYAN}[*] Python Version: $(python3 --version)${NC}"
echo -e "${CYAN}[*] Upgrading pip...${NC}"
python3 -m pip install --upgrade pip

echo -e "${CYAN}[*] Installing dependencies...${NC}"
pip3 install -r requirements.txt

echo -e "${CYAN}[*] Setting executable permissions...${NC}"
chmod +x app.py

echo -e "\n${GREEN}[+] Installation Complete!${NC}"
echo -e "${GREEN}[+] Run the toolkit with: ${CYAN}python3 app.py${NC}"
echo -e "${GREEN}[+] GitHub: ${CYAN}https://github.com/issu321/Cyber-Security-Python${NC}\n"
