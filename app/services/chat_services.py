from app.llm.base import BaseLLMClient
from app.schemas.chat import ChatRequest,ChatResponse,Message
from app.schemas.graph_schema import GraphResponse
from app.services.tutor_gate import TopicIndexEntry, build_off_topic_response, build_system_prompt_for_query, build_topic_index

MAX_HISTORY_MESSAGES = 12
class ChatService:

    def __init__(self, llm_client: BaseLLMClient):
        self.llm_client = llm_client
        self._index_cache: dict[tuple[str, int], list[TopicIndexEntry]] = {}

    def _get_or_build_index(self, course_id: str, graph: GraphResponse) -> list[TopicIndexEntry]:
        cache_key = (course_id, graph.graphVersion)
        if cache_key not in self._index_cache:
            self._index_cache[cache_key] = build_topic_index(graph)
        return self._index_cache[cache_key]
    
    def _trim_history(self, history: list[Message]) -> list[Message]:
        return history[-MAX_HISTORY_MESSAGES:]


    async def chat(self, request: ChatRequest):
        graph = request.graph
        index = self._get_or_build_index(request.course_id, graph)
        classification, system_prompt = build_system_prompt_for_query(
            request.userMessage, graph, index
        )

        if classification.tier == "off_topic":
            return build_off_topic_response(graph)

        messages = self._trim_history(request.messages) + [
            Message(role="user", content=request.userMessage)
        ]

        reply = await self.llm_client.chat(
            messages,
            system_prompt
        )
        return ChatResponse(
            content=reply
        )