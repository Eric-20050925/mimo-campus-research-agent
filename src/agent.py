from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from .config import load_settings
from .evaluator import extract_score, quality_label
from .llm import LLMClient
from .memory import JsonMemory
from .prompts import CRITIC_PROMPT, PLANNER_PROMPT, REVISER_PROMPT, WRITER_PROMPT
from .retriever import LocalRetriever
from .schema import AgentState
from .tools import AgentTools


class CampusResearchAgent:
    def __init__(self, docs_dir: str = "data/sample_docs", output_dir: str = "outputs"):
        self.settings = load_settings()
        self.llm = LLMClient(self.settings)
        self.tools = AgentTools(LocalRetriever(docs_dir))
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.memory = JsonMemory(self.output_dir / "memory.jsonl")

    def run(self, topic: str) -> AgentState:
        state = AgentState(topic=topic)

        state.plan = self._ask(PLANNER_PROMPT.format(topic=topic))
        state.evidence = self.tools.retrieve_evidence(topic, state.plan, top_k=5)

        evidence_text = self.tools.format_evidence(state.evidence)
        state.draft = self._ask(
            WRITER_PROMPT.format(topic=topic, plan=state.plan, evidence=evidence_text)
        )

        state.critique = self._ask(CRITIC_PROMPT.format(draft=state.draft))
        state.final = self._ask(
            REVISER_PROMPT.format(draft=state.draft, critique=state.critique)
        )

        score = extract_score(state.critique)
        state.metrics = {
            "model": self.settings.model,
            "mock_mode": self.llm.mock_mode,
            "evidence_count": len(state.evidence),
            "critic_score": score,
            "quality_label": quality_label(score),
            "workflow_nodes": ["planner", "retriever", "writer", "critic", "reviser", "memory"],
        }

        self.memory.append(state)
        self._save_outputs(state)
        return state

    def _ask(self, prompt: str) -> str:
        return self.llm.chat(
            [
                {"role": "system", "content": "你是一个可靠、严谨、可落地的 AI Agent 节点。"},
                {"role": "user", "content": prompt},
            ]
        )

    def _save_outputs(self, state: AgentState) -> None:
        safe_name = "".join(c for c in state.topic[:30] if c.isalnum() or c in "-_中文化遗产调研报告")
        if not safe_name:
            safe_name = "agent_report"

        md_path = self.output_dir / f"{safe_name}.md"
        json_path = self.output_dir / f"{safe_name}.json"

        md = f"""# {state.topic}

## Agent 运行指标

```json
{json.dumps(state.metrics, ensure_ascii=False, indent=2)}
```

## 研究计划

{state.plan}

## 检索证据

{self.tools.format_evidence(state.evidence)}

## 初稿

{state.draft}

## 评审意见

{state.critique}

## 最终版本

{state.final}
"""
        md_path.write_text(md, encoding="utf-8")
        json_path.write_text(json.dumps(asdict(state), ensure_ascii=False, indent=2), encoding="utf-8")
