from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mistralai.chat_models import ChatMistralAI
from langchain_core.messages import AIMessage
from app.core.config import settings


class _StringContentLLM:
    """Wraps a LangChain chat model so invoke() always returns plain string content."""

    def __init__(self, llm):
        self._llm = llm

    def invoke(self, *args, **kwargs):
        resp = self._llm.invoke(*args, **kwargs)
        content = getattr(resp, "content", "")
        if isinstance(content, list):
            text_parts = []
            for part in content:
                if isinstance(part, dict) and part.get("type") == "text":
                    text_parts.append(part.get("text", ""))
                elif isinstance(part, str):
                    text_parts.append(part)
            return AIMessage(content="".join(text_parts))
        return resp


def get_llm():
    if settings.gemini_api_key:
        return _StringContentLLM(
            ChatGoogleGenerativeAI(
                model="gemini-3.5-flash-lite",
                google_api_key=settings.gemini_api_key,
            )
        )

    if settings.mistral_api_key:
        return ChatMistralAI(
            mistral_api_key=settings.mistral_api_key,
            model="mistral-medium-latest",
            temperature=0.7,
        )

    raise ValueError("Neither GEMINI_API_KEY nor MISTRAL_API_KEY is set in environment.")
