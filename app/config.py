import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    def __init__(self):
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")
        self.anthropic_model = os.getenv(
            "ANTHROPIC_MODEL",
            "claude-sonnet-4-20250514",
        )
        self.gemini_api_key = os.getenv("GEMINI_API_KEY")
        self.gemini_model = os.getenv(
            "GEMINI_MODEL","gemini-2.5-flash-lite"
        )
        self.llm_provider = os.getenv("LLM_PROVIDER")


settings = Settings()