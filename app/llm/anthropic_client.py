from anthropic import AsyncAnthropic

from app.config import settings
from app.llm.base import BaseLLMClient
from app.schemas.chat import Message


class AnthropicClient(BaseLLMClient):

    def __init__(self):
        self.client = AsyncAnthropic(
            api_key=settings.anthropic_api_key
        )

    async def chat(self, messages: list[Message]) -> str:

        response = await self.client.messages.create(
            model=settings.anthropic_model,
            max_tokens=1024,
            messages=[
                message.model_dump()
                for message in messages
            ],
        )

        text = ""

        for block in response.content:
            if block.type == "text":
                text += block.text

        return response