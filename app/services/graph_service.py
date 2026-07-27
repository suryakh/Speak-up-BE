from datetime import datetime

from app.schemas.chat import Message

from app.llm.base import BaseLLMClient
from app.schemas.graph_schema import GenerateGraphRequest, GraphResponse
from app.prompt.graph_prompt import build_graph_prompt


class GraphService:
    def __init__(self, llm_client:BaseLLMClient ):
        self.llm_client = llm_client

    async def generate_graph(
            self,
            request: GenerateGraphRequest,
        ) -> GraphResponse:

            prompt = build_graph_prompt(request)
            print(datetime.now().strftime("%H:%M:%S"),"===start")
            graph = await self.llm_client.chat(
                messages=prompt[1],
                system_prompt=prompt[0],
            )
            print(datetime.now().strftime("%H:%M:%S"),"===end")
            return graph     