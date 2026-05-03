from __future__ import annotations

from .retriever import LocalRetriever
from .schema import Evidence


class AgentTools:
    def __init__(self, retriever: LocalRetriever):
        self.retriever = retriever

    def retrieve_evidence(self, topic: str, plan: str, top_k: int = 5) -> list[Evidence]:
        query = f"{topic}\n{plan}"
        return self.retriever.search(query, top_k=top_k)

    @staticmethod
    def format_evidence(evidence: list[Evidence]) -> str:
        if not evidence:
            return "未检索到本地证据。请在 data/sample_docs 中添加 .txt 或 .md 资料。"
        lines = []
        for idx, item in enumerate(evidence, 1):
            lines.append(
                f"[{idx}] 来源：{item.source}，相关度：{item.score:.3f}\n{item.content}"
            )
        return "\n\n".join(lines)
