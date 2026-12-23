import json
from datetime import datetime, timezone

class TaskLog:
    def __init__(self, data_dir):
        self.path = data_dir / "tasks.jsonl"
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def write(self, event, **fields):
        row = {"time": datetime.now(timezone.utc).isoformat(), "event": event, **fields}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
        return row
