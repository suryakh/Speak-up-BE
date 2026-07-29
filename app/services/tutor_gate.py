import re
from dataclasses import dataclass

from app.schemas.graph_schema import GraphResponse
from app.schemas.chat import ChatRequest,ChatResponse,Message


MATCH_THRESHOLD = 0.5  # fraction of a phrase's words that must appear in the query


@dataclass
class TopicIndexEntry:
    topic_id: str
    phrase: str


@dataclass
class ClassificationResult:
    tier: str  # "core" | "adjacent" | "off_topic"
    topic_id: str | None = None
    adjacent_tech: str | None = None
    match_score: float = 0.0


def _words(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9+#]+", text.lower()))


def build_topic_index(graph: GraphResponse) -> list[TopicIndexEntry]:
    """
    Flattens each topic's title + keywords into a phrase list for matching.
    Build this ONCE per graph (cached in tutor_chat_service), not per message.
    """
    index: list[TopicIndexEntry] = []
    for topic_id, topic in graph.topics.items():
        index.append(TopicIndexEntry(topic_id, topic.title))
        for kw in topic.keywords:
            index.append(TopicIndexEntry(topic_id, kw))
    return index


def classify_query(
    query: str, graph: GraphResponse, index: list[TopicIndexEntry]
) -> ClassificationResult:
    """
    Word-overlap matching instead of exact substring matching. A phrase like
    "typescript generics" matches a query like "what are generics?" because
    half its words ("generics") appear in the query - exact substring
    matching would miss this since the full phrase never appears verbatim.
    """
    query_words = _words(query)

    best_entry: TopicIndexEntry | None = None
    best_ratio = 0.0

    for entry in index:
        phrase_words = _words(entry.phrase)
        if not phrase_words:
            continue
        overlap = phrase_words & query_words
        ratio = len(overlap) / len(phrase_words)
        if ratio > best_ratio:
            best_ratio = ratio
            best_entry = entry

    if best_entry and best_ratio >= MATCH_THRESHOLD:
        return ClassificationResult(
            tier="core", topic_id=best_entry.topic_id, match_score=best_ratio
        )

    adjacent = next(
        (tech for tech in graph.supportingTechnologies if tech.lower() in query.lower()),
        None,
    )
    if adjacent:
        return ClassificationResult(tier="adjacent", adjacent_tech=adjacent)

    return ClassificationResult(tier="off_topic")


def build_off_topic_response(graph: GraphResponse) -> str:
    topic_titles = [graph.topics[tid].title for tid in graph.learningPath]
    return ChatResponse(
        content=f"That's outside this {graph.primaryTechnology} course. "
        f"I can help with: {', '.join(topic_titles)}."
    )


def build_adjacent_system_prompt(graph: GraphResponse, adjacent_tech: str) -> str:
    return f"""
You are a tutor for "{graph.primaryTechnology}".
The student's question touches on {adjacent_tech}, which is a supporting tool for this course
but not taught in depth here.
Give a SHORT (2-4 sentence) answer covering only the {graph.primaryTechnology}-specific angle.
Do not explain {adjacent_tech} itself in depth.
""".strip()


def build_core_system_prompt(graph: GraphResponse, topic_id: str) -> str:
    """
    This is the ONLY part of the graph sent to the LLM - one topic's slice,
    not the whole JSON. Keeps token cost flat regardless of how big the
    course graph grows.
    """
    topic = graph.topics[topic_id]
    prereq_titles = [
        graph.topics[pid].title for pid in topic.prerequisites if pid in graph.topics
    ]
    rules = "\n".join(f"- {rule}" for rule in graph.systemPromptRules)

    return f"""
You are a tutor for "{graph.primaryTechnology}".
Current topic: "{topic.title}" ({topic.conceptScope.depth} level)
Topic description: {topic.description}
Student should already know: {', '.join(prereq_titles) or 'nothing yet - this is early material'}

Course-wide teaching rules:
{rules}

Stay within {graph.primaryTechnology} concepts. If the student drifts to something unrelated,
briefly redirect them back to this course's scope.
""".strip()


def build_system_prompt_for_query(
    query: str, graph: GraphResponse, index: list[TopicIndexEntry]
) -> tuple[ClassificationResult, str | None]:
    """
    Returns (classification, system_prompt). system_prompt is None for
    off-topic queries - the caller should use build_off_topic_response()
    directly and skip the LLM call entirely (saves a full API call+cost).
    """
    result = classify_query(query, graph, index)

    if result.tier == "off_topic":
        return result, None
    if result.tier == "adjacent":
        return result, build_adjacent_system_prompt(graph, result.adjacent_tech)

    return result, build_core_system_prompt(graph, result.topic_id)
