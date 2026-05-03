from __future__ import annotations

import argparse

from .agent import CampusResearchAgent


def main() -> None:
    parser = argparse.ArgumentParser(description="CampusResearch Agent CLI")
    parser.add_argument("--topic", required=True, help="研究主题或项目主题")
    parser.add_argument("--docs-dir", default="data/sample_docs", help="本地资料目录")
    parser.add_argument("--output-dir", default="outputs", help="输出目录")
    args = parser.parse_args()

    agent = CampusResearchAgent(docs_dir=args.docs_dir, output_dir=args.output_dir)
    state = agent.run(args.topic)

    print("\n=== Agent 运行完成 ===")
    print(f"主题：{state.topic}")
    print(f"检索证据数：{state.metrics['evidence_count']}")
    print(f"评分：{state.metrics['critic_score']} / 100")
    print(f"质量标签：{state.metrics['quality_label']}")
    print("\n=== 最终版本 ===\n")
    print(state.final)


if __name__ == "__main__":
    main()
