from abc import ABC, abstractmethod
from app.schemas.chat import Message


class BaseLLMClient(ABC):

    @abstractmethod
    async def chat(self, messages:list[Message]) -> str:
        """Generate a response from the LLM."""
        pass