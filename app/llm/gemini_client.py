from google import genai
from google.genai.types import GenerateContentConfig

from app.config import settings
from app.llm.base import BaseLLMClient
from app.schemas.chat import Message


class GoogleGeminiClient(BaseLLMClient):

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

    async def chat(
        self,
        messages: list[Message],
        system_prompt: str | None = None,
    ) -> str:
        print(messages,system_prompt,"====sd")
        contents = []

        for message in messages:
            role = "model" if message.role == "assistant" else "user"

            contents.append(
                {
                    "role": role,
                    "parts": [
                        {
                            "text": message.content
                        }
                    ]
                }
            )

        config = None

        if system_prompt:
            config = GenerateContentConfig(
                system_instruction=system_prompt,
            )

        response = await self.client.aio.models.generate_content(
            model=settings.gemini_model,
            contents=contents,
            config=config,
        )

        return response.text