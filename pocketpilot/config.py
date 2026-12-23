import os
from pathlib import Path

def load_env(path=".env"):
    p = Path(path)
    if not p.exists():
        return
    for raw in p.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value

def config():
    load_env()
    data_dir = Path(os.getenv("POCKETPILOT_DATA_DIR", "~/.local/share/pocketpilot")).expanduser()
    return {
        "ai_base_url": os.getenv("AI_BASE_URL", "").rstrip("/"),
        "ai_api_key": os.getenv("AI_API_KEY", ""),
        "ai_model": os.getenv("AI_MODEL", ""),
        "accessdroid_command": os.getenv("ACCESSDROID_COMMAND", "amctl"),
        "webdroid_base_url": os.getenv("WEBDROID_BASE_URL", "http://127.0.0.1:8765").rstrip("/"),
        "data_dir": data_dir,
    }
