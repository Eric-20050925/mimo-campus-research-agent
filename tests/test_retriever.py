from pathlib import Path

from src.retriever import LocalRetriever


def test_retriever_returns_evidence(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "a.txt").write_text("三维扫描可以用于文化遗产数字化保护。", encoding="utf-8")

    retriever = LocalRetriever(docs)
    results = retriever.search("文化遗产 三维扫描", top_k=3)

    assert len(results) >= 1
    assert "三维扫描" in results[0].content
