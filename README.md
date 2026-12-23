# PocketPilot

Free-first Android automation coordinator for Termux.

## Architecture
- AccessDroid (`amctl`) controls native Android UI.
- WebDroid HTTP API controls an Android WebView browser.
- Optional OpenAI-compatible AI endpoint provides advisory planning.
- JSON workflows are deterministic, reusable and logged.

This is an MVP scaffold. It does not install Android apps or enable Accessibility permissions automatically.

## Requirements
- Android 13+ (target device: Samsung Galaxy A32 / SM-A325F)
- Termux, Python 3.11+, Git
- AccessDroid installed and enabled: https://github.com/remynopse-del/accessdroid-termux
- Optional WebDroid: https://github.com/AdrianM269/webdroid

## Install on Termux
From the project directory run:
```bash
bash scripts/install-termux.sh
```

Or manually:
```bash
pkg update -y && pkg upgrade -y
pkg install -y python git curl
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

Configure `.env`; AI fields may remain blank.

## Verify
```bash
amctl help
curl http://127.0.0.1:8765/health
pocketpilot doctor
pocketpilot browser snapshot
python -m unittest discover -s tests -v
```

## Example workflow
```bash
pocketpilot run examples/open_example_site.json
```
This opens `https://example.com` and reads a DOM snapshot.

## Browser setup and security
Build/install WebDroid using its upstream instructions. Its API should listen on `127.0.0.1:8765`. The API has no authentication: keep it on loopback and never expose it to Wi-Fi, a public IP or a tunnel.

## AI
Set `AI_BASE_URL`, `AI_MODEL`, and optionally `AI_API_KEY` to an OpenAI-compatible endpoint. Leave them blank to run without AI. A local provider is usable only if it exposes the compatible endpoint and is reachable from Termux. Standard desktop Ollama is not a native Android runtime.

AI output is advisory only; this MVP never executes arbitrary model-generated shell commands.

## Safety
- No arbitrary shell execution in workflow files.
- Explicit `http://` or `https://` URLs only.
- High-risk steps require typing `YES`.
- Do not store passwords, cookies, recovery codes or private tokens in workflows.
- Review messages, purchases, account changes and other consequential actions yourself.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Current limitations
- Free-form natural language is not yet converted into executable plans.
- AccessDroid CLI syntax can differ by version; check `amctl help`.
- Validate WebDroid endpoints against the installed release.
- Android may stop background Termux tasks under battery optimization.
- This repository contains a Termux Python package, not a native APK.

## Milestone 0
Coordinator scaffold, adapters, configuration, example workflow and unit tests.
