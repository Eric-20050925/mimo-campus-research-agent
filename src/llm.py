from __future__ import annotations

import json
from typing import Iterable

import httpx

from .config import Settings


class LLMClient:
    """OpenAI-compatible Chat Completions client.

    If MIMO_API_KEY is not configured, this client falls back to Mock mode so
    the whole Agent workflow remains runnable for GitHub reviewers.
    """

    def __init__(self, settings: Settings):
        self.settings = settings
        self.mock_mode = not bool(settings.api_key)

    def chat(self, messages: list[dict[str, str]], *, temperature: float | None = None) -> str:
        if self.mock_mode:
            return self._mock_chat(messages)

        url = f"{self.settings.base_url}/chat/completions"
        payload = {
            "model": self.settings.model,
            "messages": messages,
            "temperature": self.settings.temperature if temperature is None else temperature,
            "max_tokens": self.settings.max_tokens,
        }
        headers = {
            "Authorization": f"Bearer {self.settings.api_key}",
            "Content-Type": "application/json",
        }

        try:
            with httpx.Client(timeout=90) as client:
                response = client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
                return data["choices"][0]["message"]["content"].strip()
        except Exception as exc:
            raise RuntimeError(
                "LLM 调用失败。请检查 MIMO_API_KEY、MIMO_BASE_URL、MIMO_MODEL 是否正确。"
            ) from exc

    def _mock_chat(self, messages: list[dict[str, str]]) -> str:
        text = "\n".join(m.get("content", "") for m in messages)
        if "项目规划 Agent" in text:
            return (
                "研究目标：构建一个面向民族文化数字化调研的 AI Agent，帮助学生完成资料整理、"
                "研究问题拆解、证据检索和报告生成。\n"
                "子问题：1. 文化资源如何被数字化采集；2. 三维扫描、图像识别和文本生成如何协同；"
                "3. 本地资料如何转化为可引用证据；4. Agent 如何自评并迭代；5. 系统如何在课程项目中落地。\n"
                "资料需求：政策背景、非遗案例、三维数据采集流程、调研记录、用户反馈。\n"
                "报告结构：背景意义、系统设计、Agent 工作流、应用场景、测试计划、后续扩展。"
            )
        if "中文学术写作 Agent" in text:
            return (
                "本项目拟构建 CampusResearch Agent，一个面向高校实践调研与民族文化数字化保护的 AI 研究助手。"
                "系统针对学生在课程论文、社会实践和创新项目中常见的资料分散、结构不清、初稿质量不稳定等问题，"
                "设计了由 Planner、Retriever、Writer、Critic、Reviser 和 Memory 组成的多节点工作流。用户输入研究主题后，"
                "Planner 首先将任务拆解为研究目标、子问题和材料需求；Retriever 随后从本地资料库中检索相关证据；"
                "Writer 根据计划和证据生成报告初稿；Critic 从事实依据、工程可行性、表达质量等维度评分；"
                "Reviser 再依据评审意见输出最终版本。整个流程体现了 Agent 的任务拆解、工具调用、结果评估和迭代优化能力。"
                "\n\n在应用场景上，项目可服务于民族文化数字化调研。例如围绕皇家琉璃、传统村落、非遗技艺等主题，"
                "学生可以把访谈记录、政策文件、图片说明和调研笔记放入资料库，系统自动检索并生成结构化报告。"
                "技术上，项目采用 Python 实现，检索部分使用 TF-IDF 与余弦相似度，模型调用层兼容 Xiaomi MiMo 与其他"
                " OpenAI-compatible API，同时保留 Mock 模式，保证无密钥时也能完成演示。后续将进一步接入长上下文模型，"
                "支持更大规模资料读取、多轮研究记忆和自动生成 GitHub 项目文档。"
            )
        if "项目评审 Agent" in text:
            return (
                "评分：86/100。\n"
                "优点：系统包含多节点 Agent 流程，能够体现任务拆解、检索、写作、评价和改写闭环；"
                "项目场景真实，适合高校学生与民族文化数字化方向。\n"
                "建议：1. 增加量化测试指标；2. 更明确说明每个节点的模型调用；"
                "3. 补充 GitHub 可运行证明；4. 强化 MiMo 长上下文和 Agent 能力的使用理由。"
            )
        if "最终润色 Agent" in text:
            return (
                "我开发的 CampusResearch Agent 是一个面向高校实践调研与民族文化数字化保护的多节点 AI Agent 系统。"
                "它不是单轮问答工具，而是将一个研究主题拆解为可执行工作流：Planner 负责生成研究目标、子问题和资料需求，"
                "Retriever 调用本地资料检索工具提取证据片段，Writer 基于计划与证据生成报告初稿，Critic 从事实依据、"
                "Agent 特征、工程落地性和表达质量四个维度进行评分，Reviser 根据评审意见自动改写，Memory 则保存每次任务的"
                "主题、证据、评分和最终结果。系统形成了“输入主题—任务拆解—工具检索—生成初稿—质量评估—迭代修改—结果归档”的"
                "完整闭环，能够清晰展示 Agent 的多节点协同和工具调用能力。\n\n"
                "目前项目已完成 Python 版本实现，提供 CLI 与 Streamlit Web 两种运行方式，支持接入 Xiaomi MiMo 或其他"
                " OpenAI-compatible API；在没有 API Key 的情况下，也可以通过 Mock 模式完成流程演示，便于 GitHub 评审复现。"
                "项目重点服务民族文化数字化、非遗保护、三维数据采集和高校实践报告等场景。用户可将调研笔记、政策材料、"
                "访谈记录放入本地资料库，系统自动检索相关内容并生成带证据依据的项目说明或研究报告。后续我计划使用 MiMo 的"
                "长上下文能力处理更大规模资料，并将单次任务扩展到 5 个以上模型节点、多轮自评改写和历史记忆对比。"
                "预计每次完整运行会消耗数千到数万 Token，因此申请更高 Token 额度用于持续开发、压力测试和真实课程/实践项目验证。"
            )
        return "Mock LLM 输出：请配置 MIMO_API_KEY 以获得真实模型结果。"
