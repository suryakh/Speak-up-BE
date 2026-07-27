from fastapi import APIRouter

from app.llm.anthropic_client import AnthropicClient
from app.schemas.chat import ChatRequest
from app.services.chat_services import ChatService
from app.llm.factory import get_llm_client

router = APIRouter()

llm_client = get_llm_client()
chat_service = ChatService(llm_client)


@router.post("/chat")
async def chat(request: ChatRequest):
    return await chat_service.chat(request)