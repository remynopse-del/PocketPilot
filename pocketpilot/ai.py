import requests

class AIPlanner:
    # Advisory only: model output is never executed as code.
    def __init__(self, base_url="", api_key="", model=""):
        self.base, self.api_key, self.model = base_url.rstrip("/"), api_key, model

    @property
    def enabled(self): return bool(self.base and self.model)

    def ask(self, prompt):
        if not self.enabled:
            return {"ok": False, "error": "AI is not configured; set AI_BASE_URL and AI_MODEL in .env."}
        headers = {"Content-Type": "application/json"}
        if self.api_key: headers["Authorization"] = f"Bearer {self.api_key}"
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are PocketPilot's cautious task-planning assistant. Suggest steps only; never claim execution. Do not request secrets. Prefer read-only actions and require confirmation for consequential actions."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2
        }
        try:
            r = requests.post(self.base + "/chat/completions", headers=headers, json=payload, timeout=90)
            r.raise_for_status()
            return {"ok": True, "text": r.json()["choices"][0]["message"]["content"]}
        except (requests.RequestException, KeyError, IndexError, ValueError) as e:
            return {"ok": False, "error": str(e)}
