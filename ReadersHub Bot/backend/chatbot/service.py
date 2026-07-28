from backend.providers.factory import create_llm_provider
from backend.rag.pipeline import RagPipeline


class ChatbotService:
    def __init__(self) -> None:
        self.rag = RagPipeline()
        self.llm = create_llm_provider()

    async def answer(self, message: str) -> dict:
        context = self.rag.retrieve(message)
        prompt = self.rag.build_prompt(message, context)
        answer = await self.llm.generate(prompt)
        return {
            "answer": answer,
            "sources": [
                {"title": item["title"], "url": item["url"]}
                for item in context
            ],
        }
