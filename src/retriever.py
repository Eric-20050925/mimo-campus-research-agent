from __future__ import annotations

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .schema import Evidence


class LocalRetriever:
    """Simple local document retriever for Agent tool calls."""

    def __init__(self, docs_dir: str | Path = "data/sample_docs"):
        self.docs_dir = Path(docs_dir)
        self.docs: list[tuple[str, str]] = []
        self._load_docs()

    def _load_docs(self) -> None:
        self.docs.clear()
        if not self.docs_dir.exists():
            return
        for path in sorted(self.docs_dir.glob("**/*")):
            if path.is_file() and path.suffix.lower() in {".txt", ".md"}:
                text = path.read_text(encoding="utf-8", errors="ignore").strip()
                if text:
                    chunks = self._split_text(text)
                    for idx, chunk in enumerate(chunks, 1):
                        self.docs.append((f"{path.name}#chunk{idx}", chunk))

    @staticmethod
    def _split_text(text: str, chunk_size: int = 450) -> list[str]:
        paragraphs = [p.strip() for p in text.split("\n") if p.strip()]
        chunks: list[str] = []
        buf = ""
        for p in paragraphs:
            if len(buf) + len(p) > chunk_size and buf:
                chunks.append(buf)
                buf = p
            else:
                buf = f"{buf}\n{p}".strip()
        if buf:
            chunks.append(buf)
        return chunks

    def search(self, query: str, top_k: int = 5) -> list[Evidence]:
        if not self.docs:
            return []

        corpus = [content for _, content in self.docs]
        vectorizer = TfidfVectorizer(analyzer="char", ngram_range=(2, 4))
        matrix = vectorizer.fit_transform(corpus + [query])
        scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()

        ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)[:top_k]
        return [
            Evidence(source=self.docs[i][0], content=self.docs[i][1], score=float(score))
            for i, score in ranked
            if score > 0
        ]
