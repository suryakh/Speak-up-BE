from pydantic import BaseModel
from app.schemas.graph_schema import GraphResponse


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]
    graph: GraphResponse
    userMessage:str
    course_id:str

class ChatResponse(BaseModel):
    content: str