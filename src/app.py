from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

# Make `streamlit run src/app.py` work from the repository root.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.agent import CampusResearchAgent


st.set_page_config(page_title="CampusResearch Agent", page_icon="🤖", layout="wide")
st.title("CampusResearch Agent")
st.caption("面向民族文化数字化调研的多节点 AI 研究助手")

topic = st.text_input(
    "请输入研究主题",
    value="以三维扫描技术保护皇家琉璃文化遗产的可行性研究",
)

docs_dir = st.text_input("本地资料目录", value="data/sample_docs")

if st.button("运行 Agent", type="primary"):
    with st.spinner("Agent 正在规划、检索、写作、评审和改写..."):
        agent = CampusResearchAgent(docs_dir=docs_dir)
        state = agent.run(topic)

    st.success("运行完成")
    st.json(state.metrics)

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["最终版本", "研究计划", "证据", "初稿", "评审意见"])
    with tab1:
        st.markdown(state.final)
    with tab2:
        st.markdown(state.plan)
    with tab3:
        for ev in state.evidence:
            st.markdown(f"**{ev.source}** · score={ev.score:.3f}")
            st.write(ev.content)
            st.divider()
    with tab4:
        st.markdown(state.draft)
    with tab5:
        st.markdown(state.critique)
