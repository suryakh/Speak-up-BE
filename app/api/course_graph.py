from http.client import HTTPException
from fastapi import APIRouter
from app.services.graph_service import GraphService
from app.schemas.graph_schema import GenerateGraphRequest, GraphGenerationError
from app.llm.factory import get_llm_client



router = APIRouter()


llm_client = get_llm_client()
graph_service = GraphService(llm_client)

@router.post("/generate-graph")
async def generate_graph(request: GenerateGraphRequest):
    try:
        return await graph_service.generate_graph(request)
    except GraphGenerationError as e:
        raise HTTPException(status_code=422, etail=str(e))
