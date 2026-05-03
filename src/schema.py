from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


@dataclass
class Evidence:
    source: str
    content: str
    score: float


@dataclass
class AgentState:
    topic: str
    plan: str = ""
    evidence: list[Evidence] = field(default_factory=list)
    draft: str = ""
    critique: str = ""
    final: str = ""
    metrics: dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))
