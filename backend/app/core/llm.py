"""
LLM client configuration and initialization.
"""
import os
from langchain_openai import ChatOpenAI
from app.core.config import settings


def get_llm_client() -> ChatOpenAI:
    """
    Initialize and return OpenAI LLM client for chatbot.
    
    Returns:
        Configured ChatOpenAI instance
    """
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.0,
        streaming=True,
        api_key=settings.OPENAI_API_KEY,
    )
    
    return llm


# Global LLM instance
llm = get_llm_client()
