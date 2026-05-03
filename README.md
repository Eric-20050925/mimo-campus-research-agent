# CampusResearch Agent：面向民族文化数字化调研的 AI 研究助手

CampusResearch Agent 是一个面向高校实践调研、民族文化数字化与课程报告写作的多节点 AI Agent 系统。项目将研究主题拆解、资料检索、证据增强写作、质量评估、自动改写和历史归档整合为一个可运行的工作流，适合用于课程实践、创新项目原型和文化遗产数字化调研场景。

## 1. 项目概述

在民族文化数字化、非遗保护和高校实践调研中，学生常常需要处理分散的调研记录、政策资料、访谈文本和技术说明。传统写作方式容易出现资料整理成本高、结构不清晰、证据支撑不足、初稿质量不稳定等问题。CampusResearch Agent 通过多节点协作的方式，将复杂研究任务拆解为可执行流程，使系统不仅能够生成文本，还能够完成任务规划、工具检索、质量检查和迭代优化。

用户输入一个研究主题后，系统会自动生成研究计划，从本地资料库中检索相关证据，基于证据生成报告初稿，再通过评估节点给出质量评分和修改建议，最后输出修改后的版本，并将任务记录保存到本地记忆文件中，方便后续复盘和持续优化。

## 2. 核心功能

1. **任务规划**：根据输入主题生成研究目标、核心问题、资料需求和报告结构。
2. **本地资料检索**：从 `data/sample_docs` 中读取 Markdown 文档，并使用 TF-IDF 与余弦相似度检索相关片段。
3. **证据增强写作**：将计划和检索证据共同传入写作节点，生成结构化报告初稿。
4. **质量评估**：从事实依据、结构完整性、可落地性和表达质量四个维度进行评分。
5. **自动改写**：根据评估意见对初稿进行修订，输出最终版本。
6. **运行记忆**：将主题、计划、证据、评分、结果和元数据保存到 `outputs/memory.jsonl`。

## 3. Agent 工作流

```text
User Topic
   ↓
Planner：拆解研究任务
   ↓
Retriever：检索本地资料
   ↓
Writer：生成报告初稿
   ↓
Critic：评估内容质量
   ↓
Reviser：根据反馈改写
   ↓
Memory：保存运行记录
```

这种流程体现了 Agent 系统的典型特征：任务分解、工具调用、状态传递、结果评估和迭代优化。项目保留了清晰的模块边界，方便后续扩展更多工具节点，例如网页检索、图片 OCR、知识图谱构建、参考文献整理和多版本对比。

## 4. 快速开始

### 4.1 安装环境

```bash
git clone <your-repo-url>
cd mimo-campus-research-agent
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 4.2 配置模型接口

复制环境变量模板：

```bash
cp .env.example .env
```

然后根据实际模型服务填写：

```env
MIMO_API_KEY=your_api_key_here
MIMO_BASE_URL=https://example.com/v1
MIMO_MODEL=your_model_name
```

项目使用 OpenAI-compatible Chat Completions 接口风格，因此可以较方便地替换为不同的大模型服务。如果没有配置 API Key，系统会自动启用 Mock 模式，便于本地演示和流程测试。

### 4.3 CLI 运行

```bash
python -m src.cli --topic "以三维扫描技术保护皇家琉璃文化遗产的可行性研究"
```

运行后会在 `outputs/` 目录下生成 Markdown 报告和 JSON 运行日志。

### 4.4 Web 界面运行

```bash
streamlit run src/app.py
```

打开页面后输入研究主题，点击生成即可查看计划、证据、评分和最终报告。

## 5. 项目结构

```text
mimo-campus-research-agent/
├── data/
│   └── sample_docs/          # 示例资料，可替换为自己的调研材料
├── outputs/                  # 自动生成的报告和运行日志
├── src/
│   ├── agent.py              # 多节点 Agent 主流程
│   ├── app.py                # Streamlit Web 应用
│   ├── cli.py                # 命令行入口
│   ├── config.py             # 配置读取
│   ├── evaluator.py          # 质量评分与报告解析
│   ├── llm.py                # OpenAI-compatible 调用封装与 Mock 模式
│   ├── memory.py             # 任务记忆
│   ├── prompts.py            # Prompt 模板
│   ├── retriever.py          # 本地资料检索
│   ├── schema.py             # 数据结构
│   └── tools.py              # Agent 工具封装
├── tests/
│   └── test_retriever.py
├── .env.example
├── requirements.txt
└── README.md
```

## 6. 示例主题

可以尝试输入以下主题：

```text
以三维扫描技术保护皇家琉璃文化遗产的可行性研究
民族文化数字化保护中的三维数据采集应用
高校实践调研中 AI Agent 的资料整理与报告生成方法
非遗展陈空间数字化建模与智能写作辅助系统设计
```

## 7. 可扩展方向

- 增加网页检索工具，自动获取政策、文旅项目和非遗案例等公开资料。
- 增加图片 OCR 节点，将调研图片、展板和手写记录转化为可检索文本。
- 增加参考文献整理节点，自动生成规范化引用建议。
- 增加多轮调研记忆，让系统持续积累某一文化主题的资料库。
- 增加报告模板选择，支持课程报告、项目申报书、论文初稿和实践总结等不同输出形式。

## 8. 注意事项

本项目生成内容仅用于辅助研究和写作，最终报告仍需人工核对事实、引用来源和学术规范。示例资料仅用于演示系统流程，实际使用时应替换为真实、可靠、可引用的调研材料。
