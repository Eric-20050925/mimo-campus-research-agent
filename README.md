# CampusResearch Agent：面向民族文化数字化调研的 AI 研究助手

> 一个可落地的多节点 Agent 项目：围绕“民族文化数字化调研/课程论文/实践报告”场景，把本地资料读取、任务规划、证据检索、报告生成、质量自评和迭代改写串成闭环。项目可接入 Xiaomi MiMo、OpenAI-compatible API 或本地 Ollama 模型。

## 1. 项目亮点

CampusResearch Agent 不是简单的“聊天机器人”，而是一个可运行的研究工作流系统。用户输入研究主题后，系统会自动完成：

1. **Planner 节点**：拆解研究任务，生成调研角度、材料需求和输出结构。
2. **Retriever 工具**：从 `data/sample_docs` 或用户自备资料中检索相关证据片段。
3. **Writer 节点**：根据计划和证据生成结构化报告。
4. **Critic 节点**：从“事实依据、结构完整性、可落地性、表达质量”四个维度评分。
5. **Reviser 节点**：根据批评意见自动修改，形成最终版本。
6. **Memory 模块**：保存历史任务、评分、生成结果，便于后续持续优化。

这类“拆解 → 工具调用 → 执行 → 评价 → 优化 → 记忆”的闭环，适合展示 Agent 工程复杂度，也适合申请 MiMo Token 额度。

## 2. 适合填写申请表的项目描述

我基于 Python 构建了一个面向高校实践调研与民族文化数字化场景的多节点 AI Agent 系统 CampusResearch Agent。系统不只是调用大模型生成文本，而是将研究任务拆解为 Planner、Retriever、Writer、Critic、Reviser、Memory 六个协同节点，形成“主题输入 → 任务规划 → 本地资料检索 → 证据增强写作 → 自动质量评估 → 迭代改写 → 结果归档”的完整闭环。项目支持接入 Xiaomi MiMo / OpenAI-compatible API，也支持在无 API Key 时用规则模式运行，便于演示和测试。目前已实现 CLI 和 Streamlit Web 两种交互方式，可针对民族文化数字化、非遗保护、三维数据采集、调研报告等主题生成带证据依据的初稿，并自动给出评分和修改建议。后续计划使用 MiMo 的长上下文与 Agent 能力扩展为多资料、多轮调研、多版本对比和自动生成 GitHub/论文报告的研究助手，预计单次完整任务会包含 5 个以上模型调用节点、数千到数万 Token 上下文和多轮自评改写，因此需要申请更高 Token 额度进行持续开发与真实测试。

## 3. 快速开始

### 3.1 安装环境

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

### 3.2 配置 API Key

复制环境变量模板：

```bash
cp .env.example .env
```

然后填写：

```env
MIMO_API_KEY=你的_API_Key
MIMO_BASE_URL=https://platform.xiaomimimo.com/v1
MIMO_MODEL=mimo-v2-pro
```

如果实际开放平台提供的 Base URL 或模型名不同，请按平台控制台显示为准。本项目使用 OpenAI-compatible Chat Completions 接口风格，便于替换为其他模型。

### 3.3 CLI 运行

```bash
python -m src.cli --topic "以三维扫描技术保护皇家琉璃文化遗产的可行性研究"
```

运行后会在 `outputs/` 下生成 Markdown 报告和 JSON 运行日志。

### 3.4 Web 界面运行

```bash
streamlit run src/app.py
```

在页面中输入主题，点击生成即可。

### 3.5 无 API Key 演示

没有 API Key 也可以运行。系统会自动启用 Mock LLM，生成可演示的规则化结果：

```bash
python -m src.cli --topic "民族文化数字化保护中的三维数据采集应用"
```

## 4. 项目结构

```text
mimo-campus-research-agent/
├── data/
│   └── sample_docs/          # 示例资料，可换成自己的调研材料
├── outputs/                  # 自动生成的报告和运行日志
├── src/
│   ├── agent.py              # 多节点 Agent 主流程
│   ├── app.py                # Streamlit Web 应用
│   ├── cli.py                # 命令行入口
│   ├── config.py             # 配置读取
│   ├── evaluator.py          # 质量评分与报告解析
│   ├── llm.py                # MiMo/OpenAI-compatible 调用封装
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

## 5. 可扩展方向

- 接入 MiMo 长上下文能力，一次性读取完整论文、访谈记录、调研图片 OCR 文本。
- 增加网页检索工具，自动获取政策、文旅项目、非遗案例等公开资料。
- 增加“导师审稿 Agent”，按学术论文、实践报告、项目申报书等不同标准评分。
- 增加“GitHub 自动整理 Agent”，自动生成 README、技术路线图、运行日志和 Demo 数据。
- 增加“多轮调研记忆”，让系统持续积累某一民族文化主题的资料库。

## 6. 注意

本项目生成内容仅用于辅助研究和写作，最终报告仍需人工核对事实、引用来源和学术规范。
