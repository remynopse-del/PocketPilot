import json
from pathlib import Path

class WorkflowError(Exception): pass

class WorkflowRunner:
    def __init__(self, android, browser, log):
        self.android, self.browser, self.log = android, browser, log

    def run_file(self, filename, approve=False):
        spec = json.loads(Path(filename).read_text(encoding="utf-8"))
        if not isinstance(spec.get("steps"), list): raise WorkflowError("Workflow must contain a steps array")
        results = []
        for index, step in enumerate(spec["steps"], 1):
            action, risk = step.get("action"), step.get("risk", "low")
            if risk not in ("low", "medium", "high"): raise WorkflowError(f"Invalid risk in step {index}")
            if risk == "high" and not approve:
                if input(f"Step {index} is HIGH RISK ({action}). Type YES to continue: ") != "YES":
                    self.log.write("step_skipped", step=index, action=action, reason="not approved")
                    results.append({"ok": False, "skipped": True, "reason": "not approved"})
                    break
            if action == "browser.navigate": result = self.browser.navigate(step["url"])
            elif action == "browser.snapshot": result = self.browser.snapshot()
            elif action == "browser.wait_for_text": result = self.browser.wait_for_text(step["text"], step.get("timeout_ms", 5000))
            elif action == "browser.click": result = self.browser.click(step["element_id"])
            elif action == "browser.type": result = self.browser.type_text(step["element_id"], step["text"], step.get("submit", False))
            elif action == "android.click_text": result = self.android.click_text(step["text"])
            elif action == "android.type": result = self.android.type_text(step["text"])
            elif action == "android.scroll": result = self.android.scroll(step.get("direction", "down"))
            elif action == "android.back": result = self.android.back()
            else: raise WorkflowError(f"Unsupported action in step {index}: {action}")
            self.log.write("step_finished", step=index, action=action, ok=bool(result.get("ok")))
            results.append(result)
            if not result.get("ok"): break
        return results
