import json
import re
from typing import Protocol

from app.prompt.graph_prompt import build_graph_prompt
from app.schemas.chat import Message
from app.schemas.graph_schema import (
    GenerateGraphRequest,
    GraphGenerationError,
    GraphResponse,
)


class ChatClient(Protocol):
    """
    Matches the real shape of GoogleGeminiClient.chat (and BaseLLMClient,
    if you already have that abstract base - you can type-hint against
    that instead of this Protocol if you prefer, same effect).
    """

    async def chat(
        self, messages: list[Message], system_prompt: str | None = None
    ) -> str:
        ...


def extract_json(raw_text: str) -> dict:
    """
    Plain-text LLM output is unreliable: models sometimes wrap JSON in
    ```json ... ``` fences, or add a stray sentence before/after it.
    This strips fences if present, then finds the outermost {...} block
    and parses that, instead of assuming the whole string is clean JSON.
    """
    text = raw_text.strip()

    fence_match = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    if fence_match:
        text = fence_match.group(1)

    if not text.startswith("{"):
        brace_match = re.search(r"\{.*\}", text, re.DOTALL)
        if brace_match:
            text = brace_match.group(0)

    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise GraphGenerationError(
            f"Could not parse LLM output as JSON: {e}\nRaw output: {raw_text[:500]}"
        )


class GraphService:
    def __init__(self, chat_client: ChatClient):
        self.chat_client = chat_client

    async def generate_graph(self, request: GenerateGraphRequest) -> GraphResponse:
        system_prompt, messages = build_graph_prompt(request)

        raw_text = await self.chat_client.chat(
            messages=messages, system_prompt=system_prompt
        )

        raw_dict = extract_json(raw_text)

        try:
            graph = GraphResponse.model_validate(raw_dict)
        except Exception as e:
            raise GraphGenerationError(f"LLM output failed schema validation: {e}")

        return graph
