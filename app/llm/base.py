from abc import ABC, abstractmethod
from app.schemas.chat import Message


class BaseLLMClient(ABC):

    @abstractmethod
    async def chat(self, messages:list[Message],system_prompt:str | None = None,) -> str:
        """Generate a response from the LLM."""
        pass