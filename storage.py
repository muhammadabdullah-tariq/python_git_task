"""Load and save tasks as JSON so they survive between runs."""

import json
from pathlib import Path

DEFAULT_FILE = Path("tasks.json")


def load_tasks(path=DEFAULT_FILE):
    path = Path(path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_tasks(tasks, path=DEFAULT_FILE):
    Path(path).write_text(json.dumps(tasks, indent=2), encoding="utf-8")
