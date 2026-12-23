import requests

class BrowserController:
    def __init__(self, base_url, timeout=15):
        self.base, self.timeout = base_url.rstrip("/"), timeout
        self.session = requests.Session()

    def _request(self, method, path, payload=None):
        try:
            r = self.session.request(method, self.base + path, json=payload, timeout=self.timeout)
            r.raise_for_status()
            try: data = r.json()
            except ValueError: data = r.text[:12000]
            return {"ok": True, "data": data}
        except requests.RequestException as e:
            return {"ok": False, "error": str(e)}

    def health(self): return self._request("GET", "/health")
    def snapshot(self): return self._request("GET", "/snapshot")
    def navigate(self, url):
        if not url.startswith(("https://", "http://")):
            raise ValueError("Only explicit http:// or https:// URLs are allowed")
        return self._request("POST", "/navigate", {"url": url})
    def click(self, element_id): return self._request("POST", "/click", {"id": int(element_id)})
    def type_text(self, element_id, text, submit=False):
        return self._request("POST", "/type", {"id": int(element_id), "text": text, "submit": bool(submit)})
    def wait_for_text(self, text, timeout_ms=5000):
        return self._request("POST", "/wait_for", {"condition": "text", "value": text, "timeout_ms": int(timeout_ms)})
