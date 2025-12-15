"""
Pydantic schemas for API request/response models.
"""
from typing import Optional, List
from pydantic import BaseModel


# User schemas
class UserCreate(BaseModel):
    """Schema for creating a new user."""
    email: str
    username: str


class UserResponse(BaseModel):
    """Schema for user response."""
    email: str
    username: str


# Thread schemas
class ThreadResponse(BaseModel):
    """Schema for thread response."""
    thread_id: str
    first_message: Optional[str] = None
    created_at: str
    updated_at: str
    is_favorite: bool = False


class ThreadListResponse(BaseModel):
    """Schema for listing threads."""
    user_email: str
    threads: List[ThreadResponse]




# Chatbot request schemas

class ChatRequest(BaseModel):
    """Schema for chatbot requests."""
    message: str
    thread_id: str  # Always required - frontend generates UUID for new conversations
    user_email: Optional[str] = None



