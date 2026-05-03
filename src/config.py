from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str | None
    base_url: str
    model: str
    temperature: float
    max_tokens: int


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        api_key=os.getenv("MIMO_API_KEY") or None,
        base_url=os.getenv("MIMO_BASE_URL", "https://platform.xiaomimimo.com/v1").rstrip("/"),
        model=os.getenv("MIMO_MODEL", "mimo-v2-pro"),
        temperature=float(os.getenv("TEMPERATURE", "0.4")),
        max_tokens=int(os.getenv("MAX_TOKENS", "2200")),
    )
