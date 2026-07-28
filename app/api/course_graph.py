from fastapi import APIRouter
from app.services.graph_service import GraphService
from app.schemas.graph_schema import GenerateGraphRequest
from app.llm.factory import get_llm_client



router = APIRouter()


llm_client = get_llm_client()
graph_service = GraphService(llm_client)

@router.post("/generate-graph")
async def generate_graph(request: GenerateGraphRequest):
    return await graph_service.generate_graph(request)