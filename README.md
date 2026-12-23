# PocketPilot

Free-first Android automation coordinator for Termux.

## What is installed

PocketPilot is a Python package/CLI, not an Android APK. It coordinates two separate Android services:

- **AccessDroid + `amctl`** — native Android taps, text entry, scrolling and Back through an AccessibilityService.
- **WebDroid** — optional floating WebView browser controlled through a localhost HTTP API.
- **Optional AI planner** — sends prompts to a configured OpenAI-compatible endpoint. AI output is advisory only.

Installing PocketPilot does not install or start either Android service, and it cannot enable Android permissions automatically.

## Requirements

- Android 13+ (tested target: Samsung Galaxy A32 / SM-A325F)
- Termux from a compatible source, Python 3.11+, Git
- AccessDroid installed and its AccessibilityService manually enabled
- Optional: WebDroid installed, launched and connected to Termux

## Install PocketPilot in Termux

From the repository directory:

```bash
cd ~/PocketPilot
bash scripts/install-termux.sh
source .venv/bin/activate
```

If you already installed it, do not reinstall just to run checks:

```bash
cd ~/PocketPilot
source .venv/bin/activate
```

Run each command separately (or paste the whole block with the line breaks preserved):

```bash
pocketpilot doctor
pocketpilot android-help
python -m unittest discover -s tests -v
```

**Important:** do not join unrelated commands. The command `python -m unittest discover -s tests -vpkg update -y` is invalid because `-y` is passed to Python's unittest parser. Run package commands with `pkg` on their own line.

## Diagnose the phone integrations

Run this helper to check for `amctl`, ADB authorization/reverse, and local WebDroid health endpoints:

```bash
cd ~/PocketPilot
bash scripts/diagnose-termux.sh
```

It only reads local status and does not enable permissions, install APKs, or expose a network port.

## Native Android control: AccessDroid

AccessDroid is the required component for native UI automation. The service must be enabled by the user in Android Settings.

Upstream project and installation instructions:
https://github.com/yashas-13/accessdroid-termux

The upstream project documents a one-step Termux installer:

```bash
bash <(curl -sL https://raw.githubusercontent.com/yashas-13/accessdroid-termux/master/accessdroid/install.sh)
```

Review the installer/source before running it. After installation:

1. Open Android Settings → Accessibility → Downloaded/Installed apps (wording varies).
2. Enable **AccessDroid**.
3. Return to Termux and run:

```bash
command -v amctl
amctl help
```

If `amctl` is not found, the CLI installation/PATH setup is incomplete. If commands report that the AccessibilityService is disabled, enable it in Settings. AccessDroid does not require root or wireless ADB for its normal tap/type/scroll controls.

## Optional browser control: WebDroid

WebDroid is a separate Android app. PocketPilot cannot start it merely by calling its HTTP API.

Upstream project:
https://github.com/AdrianM269/webdroid

The upstream quick start builds the APK with JDK 17 and Android SDK tooling (the project documents a proot-based setup), installs it, grants the Android overlay permission, launches its BrowserActivity, and connects the Termux ADB transport. Follow the current upstream `docs/SETUP.md` for the complete build requirements.

After installing WebDroid:

1. Open WebDroid on the phone and grant **Display over other apps** when Android asks.
2. Keep the app's browser service running.
3. Establish an ADB connection from Termux using Android Wireless debugging (or another trusted ADB connection). Install Termux's ADB tools if needed: `pkg install android-tools`.
4. Once `adb devices` shows the phone as connected, run:

```bash
cd ~/PocketPilot
bash scripts/connect-webdroid.sh
```

The standard WebDroid API in this project listens on port **8765**. If your running compatible service really listens on port **9000**, verify its `/health` endpoint first, then set `WEBDROID_BASE_URL=http://127.0.0.1:9000` in `~/PocketPilot/.env`. Do not assume that a different app/server on port 9000 implements the WebDroid API.

A refused connection means the service is not listening, the ADB reverse is missing, or the connection is not active. It does **not** mean PocketPilot failed to install.

WebDroid's API has no authentication. Keep it on loopback/ADB reverse only. Never expose port 8765 or 9000 to Wi-Fi, the public internet, or a tunnel.

## Configure PocketPilot

The defaults are suitable for the local WebDroid API:

```dotenv
WEBDROID_BASE_URL=http://127.0.0.1:8765
ACCESSDROID_COMMAND=amctl
```

AI is optional. Leave `AI_BASE_URL`, `AI_API_KEY`, and `AI_MODEL` blank to use PocketPilot without an AI provider. Only configure an endpoint you trust; do not paste API keys into chat or commit them to GitHub.

## Verify the integrations

```bash
pocketpilot doctor
pocketpilot android-help
pocketpilot browser health
pocketpilot browser snapshot
python -m unittest discover -s tests -v
```

A healthy `doctor` result should show the AccessDroid help command succeeding and WebDroid health returning successfully. WebDroid checks will fail until its app/service is running and the local ADB reverse is established.

## Example workflow

```bash
pocketpilot run examples/open_example_site.json
```

This opens `https://example.com` in WebDroid and reads a DOM snapshot. Re-snapshot after page changes before using element IDs.

## Safety and limitations

- Workflow actions are allow-listed; workflow files cannot execute arbitrary shell commands.
- Only explicit `http://` and `https://` URLs are accepted.
- High-risk workflow steps require typing `YES` unless explicitly approved at the CLI.
- AI output is advisory and is never executed as shell code.
- Do not store passwords, cookies, recovery codes, or private tokens in workflows.
- Review messages, purchases, account changes and other consequential actions yourself.
- Android may stop background Termux tasks under battery optimization; configure battery use deliberately.
- This repository is a Termux Python package, not a native APK.
- Free-form natural-language-to-action planning is not implemented yet.
- Exact Android permission screens and ADB pairing must be completed on the phone.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Milestone 0

Coordinator scaffold, adapters, configuration, example workflow and unit tests. The next milestone is verified on-device integration with AccessDroid and WebDroid.
