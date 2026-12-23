#!/data/data/com.termux/files/usr/bin/bash
set -u

ok() { printf '[OK] %s\n' "$1"; }
warn() { printf '[WARN] %s\n' "$1"; }
info() { printf '[INFO] %s\n' "$1"; }

printf 'PocketPilot Android/Termux diagnostics\n\n'

if command -v amctl >/dev/null 2>&1; then
  ok "amctl found at $(command -v amctl)"
  if amctl help >/dev/null 2>&1; then
    ok "amctl responds to help"
  else
    warn "amctl exists but did not respond successfully; check AccessDroid is installed and its AccessibilityService is enabled."
  fi
else
  warn "amctl is missing from PATH."
  info "Install AccessDroid + amctl using the upstream instructions:"
  info "https://github.com/yashas-13/accessdroid-termux"
  info "The installer is: bash <(curl -sL https://raw.githubusercontent.com/yashas-13/accessdroid-termux/master/accessdroid/install.sh)"
fi

printf '\n'
if command -v adb >/dev/null 2>&1; then
  adb devices -l
  if adb devices | awk 'NR > 1 && $2 == "device" { found=1 } END { exit !found }'; then
    ok "An authorized ADB device is connected"
    if adb reverse --list 2>/dev/null | grep -q 'tcp:8765'; then
      ok "ADB reverse for WebDroid port 8765 is configured"
    else
      warn "No ADB reverse for port 8765. Run: adb reverse tcp:8765 tcp:8765"
    fi
  else
    warn "No authorized ADB device. Enable Developer options > Wireless debugging, pair, then connect with adb."
  fi
else
  warn "adb is not installed. Install with: pkg install android-tools"
fi

printf '\n'
if command -v curl >/dev/null 2>&1; then
  for port in 8765 9000; do
    if curl -fsS --max-time 2 "http://127.0.0.1:${port}/health" >/dev/null 2>&1; then
      ok "HTTP health endpoint responds on 127.0.0.1:${port}"
      if [ "$port" = "9000" ]; then
        info "If this is your intended WebDroid-compatible API, set WEBDROID_BASE_URL=http://127.0.0.1:9000 in ~/PocketPilot/.env"
      fi
    else
      warn "No /health response on 127.0.0.1:${port}"
    fi
  done
else
  warn "curl is not installed. Install with: pkg install curl"
fi

printf '\n'
info "Run checks separately (do not append pkg commands to Python):"
info "cd ~/PocketPilot && source .venv/bin/activate"
info "pocketpilot doctor"
info "python -m unittest discover -s tests -v"
