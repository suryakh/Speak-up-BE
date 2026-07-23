from app.llm.base import BaseLLMClient
from app.schemas.chat import ChatRequest
from app.schemas.chat import ChatResponse


class ChatService:

    def __init__(self, llm_client: BaseLLMClient):
        self.llm_client = llm_client

    async def chat(self, request: ChatRequest):
        reply = await self.llm_client.chat(
            request.messages
        )
        return ChatResponse(
            content=reply.content[0].text
        )