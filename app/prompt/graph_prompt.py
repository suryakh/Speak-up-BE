from app.schemas.chat import Message
from app.schemas.graph_schema import GenerateGraphRequest

GRAPH_SYSTEM_PROMPT = """
You are an expert curriculum architect and FUll stack developer who designs learning graphs for technical courses.

Output must be a single JSON object matching exactly this shape:

{
  "graphVersion": 1,
  "primaryTechnology": string,
  "supportingTechnologies": string[],
  "topics": {
    "<topic-id>": {
      "id": string,               // kebab-case, must equal the object key
      "title": string,
      "description": string,
      "estimated_minutes": number,
      "prerequisites": string[],  // topic ids that must be understood first; [] if none
      "keywords": string[],       // 3-8 alternate phrasings a student might use to ask about this topic
      "conceptScope": { "depth": "beginner" | "intermediate" | "advanced" }
    }
  },
  "learningPath": string[],       // topic ids in a valid learning order
  "systemPromptRules": string[]   // rules a tutor should follow when teaching this course
}

Rules:
- topic ids must be unique, lowercase, kebab-case, and match their object key exactly.
- learningPath must only reference ids that exist in "topics".
- prerequisites must only reference ids that exist in "topics", and must not form a cycle.
- Include ONLY concepts core to the subject in "topics". List commonly-combined tools/frameworks
  that are NOT taught in depth under "supportingTechnologies" instead.
- Return ONLY the JSON object. No markdown, no code fences, no commentary before or after it.
""".strip()


def build_graph_prompt(request: GenerateGraphRequest) -> tuple[str, list[Message]]:
    user_prompt = f"""
Generate a learning graph for the following course.

Title: {request.title}
Description: {request.description}
Difficulty: {request.difficulty.value}
""".strip()

    messages = [Message(role="user", content=user_prompt)]
    return GRAPH_SYSTEM_PROMPT, messages
