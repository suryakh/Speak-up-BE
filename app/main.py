from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="SpeakUp AI",
    description="AI Service responsible for LLM interactions",
    version="0.1.0",
)

app.include_router(router)