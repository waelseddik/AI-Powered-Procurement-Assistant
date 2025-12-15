"""
State definitions for LangGraph workflows.
"""
from typing import TypedDict, List, Annotated
from langchain_core.messages import BaseMessage
import operator


class ChatbotState(TypedDict):
    """State for the MongoDB Chatbot workflow."""
    messages: Annotated[List[BaseMessage], operator.add]
