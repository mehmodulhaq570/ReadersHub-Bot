from fastapi import APIRouter
from pydantic import BaseModel

from backend.chatbot.service import ChatbotService

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[dict[str, str]] = []


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    service = ChatbotService()
    result = await service.answer(request.message)
    return ChatResponse(**result)
