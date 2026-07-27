
from pydantic import BaseModel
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

class Topic(BaseModel):
    id: str
    title: str
    description: str
    estimated_minutes: int

class ConceptScope(BaseModel):
    depth: str
    reason: Optional[str] = None

class GraphResponse(BaseModel):
    graphVersion: int
    primaryTechnology: str
    supportingTechnologies: List[str]
    topics: List[Topic]
    conceptScopes: Dict[str, ConceptScope]
    learningPath: List[str]
    systemPromptRules: List[str]