from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .schema import AgentState


class JsonMemory:
    def __init__(self, path: str | Path = "outputs/memory.jsonl"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def append(self, state: AgentState) -> None:
        data = asdict(state)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(data, ensure_ascii=False) + "\n")

    def recent(self, limit: int = 5) -> list[dict]:
        if not self.path.exists():
            return []
        lines = self.path.read_text(encoding="utf-8").splitlines()
        return [json.loads(line) for line in lines[-limit:]]
