import subprocess

class AndroidController:
    def __init__(self, command="amctl"):
        self.command = command

    def run(self, *args, timeout=20):
        try:
            p = subprocess.run([self.command, *map(str, args)], capture_output=True,
                               text=True, timeout=timeout, check=False)
        except FileNotFoundError:
            return {"ok": False, "error": f"{self.command!r} not found; install AccessDroid and amctl."}
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": "Android command timed out."}
        return {"ok": p.returncode == 0, "returncode": p.returncode,
                "stdout": p.stdout[-8000:], "stderr": p.stderr[-4000:]}

    def help(self): return self.run("help")
    def tap(self, x, y): return self.run("tap", int(x), int(y))
    def click_text(self, text): return self.run("click", text)
    def type_text(self, text): return self.run("type", text)
    def scroll(self, direction="down"):
        if direction not in ("up", "down"): raise ValueError("direction must be up or down")
        return self.run("scroll", direction)
    def back(self): return self.run("back")
