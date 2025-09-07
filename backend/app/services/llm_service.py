from typing import Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from ..core.config import settings


class LLMService:
    def __init__(self, provider: Optional[str] = None, model: Optional[str] = None, api_key: Optional[str] = None):
        self.provider = (provider or settings.LLM_PROVIDER or "").lower()
        self.model = model or settings.LLM_MODEL
        # Optional override; if None we'll pull from provider-specific env
        self.api_key_override = api_key

    def _chat(self, model: Optional[str] = None):
        if not self.provider:
            raise ValueError("LLM_PROVIDER is not set")
        if self.provider == "groq":
            try:
                from langchain_groq import ChatGroq
            except Exception as e:
                raise RuntimeError("langchain-groq is not installed. Add it to requirements.") from e
            key = self.api_key_override or settings.GROQ_API_KEY
            if not key:
                raise ValueError("Missing GROQ_API_KEY")
            kwargs = {"model": model or self.model, "api_key": key}
            # Forward any provider-specific params from env without hardcoding
            if isinstance(settings.LLM_PARAMS, dict):
                kwargs.update(settings.LLM_PARAMS)
            return ChatGroq(**kwargs)
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")

    def summarize_text(self, text: str, bullets: int = 5) -> str:
        if not settings.LLM_ENABLED:
            raise ValueError("LLM is disabled (LLM_ENABLED=0)")
        tmpl = ChatPromptTemplate.from_messages([
            ("system", "You are a concise study assistant."),
            (
                "human",
                "Summarize the following content into {bullets} crisp bullet points focusing on key facts, definitions, and formulas.\n\nContent:\n{content}",
            ),
        ])
        # Prepare ordered list of models to try (primary then fallbacks from env)
        models_to_try = []
        if self.model:
            models_to_try.append(self.model)
        for m in settings.LLM_FALLBACK_MODELS:
            if m not in models_to_try:
                models_to_try.append(m)

        last_err: Optional[Exception] = None
        if not models_to_try:
            raise ValueError("LLM_MODEL is not set and no LLM_FALLBACK_MODELS provided")
        for model in models_to_try:
            try:
                chain = tmpl | self._chat(model=model) | StrOutputParser()
                return chain.invoke({"content": text[:100000], "bullets": bullets})
            except Exception as e:
                last_err = e
                continue
        # If all models failed, bubble up the last error
        raise last_err if last_err else RuntimeError("LLM call failed")
