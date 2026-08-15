from langchain_mistralai.chat_models import ChatMistralAI
from app.core.config import settings

def get_llm():
    if not settings.mistral_api_key:
        raise ValueError("MISTRAL_API_KEY is not set in environment.")
    
    # We use mistral-large-latest or mistral-medium as per standard Mistral AI chat models
    return ChatMistralAI(
        mistral_api_key=settings.mistral_api_key,
        model="mistral-large-latest",
        temperature=0.7
    )
