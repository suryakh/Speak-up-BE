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


settings = Settings()