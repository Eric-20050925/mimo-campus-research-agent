from __future__ import annotations

import re


def extract_score(critique: str) -> int | None:
    match = re.search(r"(\d{1,3})\s*/\s*100", critique)
    if match:
        score = int(match.group(1))
        return max(0, min(score, 100))
    match = re.search(r"评分[:：]\s*(\d{1,3})", critique)
    if match:
        score = int(match.group(1))
        return max(0, min(score, 100))
    return None


def quality_label(score: int | None) -> str:
    if score is None:
        return "未解析"
    if score >= 90:
        return "优秀"
    if score >= 80:
        return "良好"
    if score >= 70:
        return "可用"
    return "需要明显修改"
