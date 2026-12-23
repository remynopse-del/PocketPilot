#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail

if ! command -v adb >/dev/null 2>&1; then
  echo "ADB is not installed. In Termux run: pkg install android-tools" >&2
  exit 1
fi

devices="$(adb devices | awk 'NR > 1 && $2 == "device" { print $1 }')"
count="$(printf '%s\n' "$devices" | sed '/^$/d' | wc -l | tr -d ' ')"
if [ "$count" -eq 0 ]; then
  echo "No authorized ADB device is connected." >&2
  echo "Enable Android Developer options → Wireless debugging, pair/connect with adb, then rerun." >&2
  adb devices
  exit 1
fi
if [ "$count" -gt 1 ]; then
  echo "More than one ADB device is connected. Disconnect extras, then rerun." >&2
  adb devices
  exit 1
fi

adb reverse tcp:8765 tcp:8765
echo "ADB reverse configured for WebDroid (127.0.0.1:8765)."
if command -v curl >/dev/null 2>&1; then
  curl --fail --silent --show-error --max-time 5 http://127.0.0.1:8765/health
  printf '\n'
else
  echo "Install curl to verify WebDroid: pkg install curl"
fi
