import json, tempfile, unittest
from pathlib import Path
from pocketpilot.browser import BrowserController
from pocketpilot.workflows import WorkflowRunner, WorkflowError

class Dummy:
    def navigate(self, url): return {"ok": True}
    def snapshot(self): return {"ok": True}
    def wait_for_text(self, *a): return {"ok": True}
    def click(self, *a): return {"ok": True}
    def type_text(self, *a): return {"ok": True}
    def click_text(self, *a): return {"ok": True}
    def scroll(self, *a): return {"ok": True}
    def back(self): return {"ok": True}
class Log:
    def write(self, *a, **k): pass

class SafetyTests(unittest.TestCase):
    def test_rejects_javascript_url(self):
        with self.assertRaises(ValueError):
            BrowserController("http://127.0.0.1:8765").navigate("javascript:alert(1)")
    def test_rejects_unknown_action(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"bad.json"
            f.write_text(json.dumps({"steps":[{"action":"shell.exec"}]}))
            with self.assertRaises(WorkflowError):
                WorkflowRunner(Dummy(), Dummy(), Log()).run_file(f)
    def test_high_risk_requires_confirmation(self):
        import builtins
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"risky.json"
            f.write_text(json.dumps({"steps":[{"action":"android.back","risk":"high"}]}))
            old = builtins.input
            builtins.input = lambda _: "NO"
            try: result = WorkflowRunner(Dummy(), Dummy(), Log()).run_file(f)
            finally: builtins.input = old
            self.assertTrue(result[0]["skipped"])

if __name__ == "__main__": unittest.main()
