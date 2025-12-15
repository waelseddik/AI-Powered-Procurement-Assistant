"""
SQLAlchemy database models for the application.
Contains User and Thread models with relationships.
"""
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class User(Base):
    """User model for storing user information."""
    __tablename__ = "users"
    
    email = Column(String, primary_key=True, index=True)
    username = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship to threads
    threads = relationship(
        "Thread",
        back_populates="user",
        lazy="selectin",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<User(email='{self.email}', username='{self.username}')>"


class Thread(Base):
    """Thread model for storing conversation threads."""
    __tablename__ = "threads"
    
    thread_id = Column(String, primary_key=True, index=True)
    user_email = Column(String, ForeignKey("users.email", ondelete="CASCADE"), nullable=False)
    first_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )
    
    
    # Relationship to user
    user = relationship("User", back_populates="threads", lazy="selectin")
    
    def __repr__(self):
        return f"<Thread(thread_id='{self.thread_id}', user_email='{self.user_email}')>"
