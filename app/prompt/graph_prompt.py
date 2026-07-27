from app.schemas.chat import Message
from app.schemas.graph_schema import GenerateGraphRequest


GRAPH_SYSTEM_PROMPT = """
You are an expert curriculum architect.

Your responsibility is to design high-quality learning graphs for technical courses.

Rules:
- Produce a logical learning path.
- Start with beginner fundamentals.
- Progress gradually to advanced topics.
- Only include concepts directly related to the course.
- Supporting technologies are allowed only when required.
- Keep topic ids lowercase using kebab-case.
- Topic ids must be unique.
- learningPath must reference valid topic ids.
- Every conceptScope must include a valid depth.
- Never invent unrelated technologies.
- Return only valid JSON.
- Do not include markdown.
- Do not include explanations.
"""


def build_graph_prompt(
    request: GenerateGraphRequest,
) -> tuple[str, list[Message]]:

    user_prompt = f"""
Generate a learning graph for the following course.

Title:
{request.title}

Description:
{request.description}

Difficulty:
{request.difficulty.value}
""".strip()

    return (
        GRAPH_SYSTEM_PROMPT,
        [
            Message(
                role="user",
                content=user_prompt,
            )
        ],
    )