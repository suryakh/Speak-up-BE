
from pydantic import BaseModel, field_validator
from typing import List, Dict, Optional
from enum import Enum

class Difficulty(str, Enum):
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"


class GenerateGraphRequest(BaseModel):
    title: str
    description: str
    difficulty: Difficulty

class ConceptScope(BaseModel):
    depth: str
    reason: Optional[str] = None
class Topic(BaseModel):
    id: str
    title: str
    description: str
    estimated_minutes: int
    prerequisites: List[str]
    keywords:List[str]
    conceptScope: ConceptScope


class GraphResponse(BaseModel):
    graphVersion: int
    primaryTechnology: str
    supportingTechnologies: List[str]
    topics: Dict[str,Topic]
    learningPath: List[str]
    systemPromptRules: List[str]

    @field_validator("learningPath")
    @classmethod
    def check_learning_path(cls,v,info):
        topics = info.data.get("topics", {})
        unknown = [t for t in v if t not in topics]
        if unknown:
            raise ValueError(f"learningPath references unknown topic ids: {unknown}")
        return v

class GraphGenerationError(Exception):
    pass
