import argparse, json
from .config import config
from .android import AndroidController
from .browser import BrowserController
from .ai import AIPlanner
from .logging_store import TaskLog
from .workflows import WorkflowRunner

def main():
    c = config()
    android = AndroidController(c["accessdroid_command"])
    browser = BrowserController(c["webdroid_base_url"])
    log = TaskLog(c["data_dir"])
    ai = AIPlanner(c["ai_base_url"], c["ai_api_key"], c["ai_model"])
    p = argparse.ArgumentParser(prog="pocketpilot", description="Android automation coordinator")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    sub.add_parser("android-help")
    ask = sub.add_parser("ask"); ask.add_argument("prompt")
    b = sub.add_parser("browser"); bs = b.add_subparsers(dest="browser_cmd", required=True)
    bs.add_parser("health"); bs.add_parser("snapshot")
    nav = bs.add_parser("navigate"); nav.add_argument("url")
    run = sub.add_parser("run"); run.add_argument("workflow"); run.add_argument("--approve-high-risk", action="store_true")
    a = p.parse_args()
    if a.cmd == "doctor":
        out = {"android_amctl": android.help(), "webdroid": browser.health(),
               "ai_configured": ai.enabled, "data_directory": str(c["data_dir"])}
    elif a.cmd == "android-help": out = android.help()
    elif a.cmd == "ask": out = ai.ask(a.prompt)
    elif a.cmd == "browser":
        out = browser.health() if a.browser_cmd == "health" else browser.snapshot() if a.browser_cmd == "snapshot" else browser.navigate(a.url)
    else:
        out = WorkflowRunner(android, browser, log).run_file(a.workflow, approve=a.approve_high_risk)
    print(json.dumps(out, indent=2))
