import os
import json
from dotenv import load_dotenv, find_dotenv


from typing import Optional, List


class Settings:
    def __init__(self) -> None:
        # Load .env and force it to override any existing shell env for consistency
        load_dotenv(find_dotenv(), override=True)
        # API keys
        self.GROQ_API_KEY: Optional[str] = os.getenv("GROQ_API_KEY")

        # LLM config (must come from env/.env; no hardcoded defaults)
        self.LLM_PROVIDER: Optional[str] = os.getenv("LLM_PROVIDER")
        self.LLM_MODEL: Optional[str] = os.getenv("LLM_MODEL")
        self.LLM_ENABLED: bool = os.getenv("LLM_ENABLED", "0") == "1"

        # Optional comma-separated fallback models, e.g., "mixtral-8x7b-32768,llama3-70b-8192"
        raw_fallback = os.getenv("LLM_FALLBACK_MODELS", "")
        self.LLM_FALLBACK_MODELS: List[str] = [m.strip() for m in raw_fallback.split(",") if m.strip()]

        # Optional JSON string of provider-specific params forwarded to the SDK
        # Example: {"temperature": 0.2, "top_p": 0.9, "max_completion_tokens": 2048}
        raw_params = os.getenv("LLM_PARAMS", "")
        try:
            self.LLM_PARAMS = json.loads(raw_params) if raw_params else {}
        except Exception:
            self.LLM_PARAMS = {}


settings = Settings()
