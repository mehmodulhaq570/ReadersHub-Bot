from backend.rag.prompts import build_answer_prompt
from backend.rag.store import ArticleVectorStore


class RagPipeline:
    def __init__(self) -> None:
        self.store = ArticleVectorStore()

    def retrieve(self, query: str) -> list[dict]:
        return self.store.search(query, limit=5)

    def build_prompt(self, question: str, context: list[dict]) -> str:
        return build_answer_prompt(question, context)
