from langchain_groq import ChatGroq
from langchain_core.language_models.chat_models import BaseChatModel
from app.core.config import settings
from app.core.logging import logger


_llm_instance: BaseChatModel | None = None


def get_llm() -> BaseChatModel:
    """
    Returns a singleton Groq LLM instance configured for
    planner-only reasoning and LangSmith tracing.

    This is the ONLY place where an LLM is initialized.
    """
    global _llm_instance

    if _llm_instance is not None:
        return _llm_instance

    logger.info("Initializing Groq LLM (planner-only)")

    llm = ChatGroq(
        api_key=settings.GROQ_API_KEY.get_secret_value(),
        model=settings.GROQ_MODEL,
        temperature=settings.GROQ_TEMPERATURE,
        max_tokens=settings.GROQ_MAX_TOKENS,
    )

    _llm_instance = llm
    return _llm_instance
