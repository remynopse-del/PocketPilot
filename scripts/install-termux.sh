#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
pkg update -y
pkg install -y python git
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
if [ ! -f .env ]; then cp .env.example .env; fi
echo "PocketPilot installed. Run: source .venv/bin/activate && pocketpilot doctor"
