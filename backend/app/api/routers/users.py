"""
User management API routes.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas.workflow import UserCreate, UserResponse
from app.core.database import get_db
from app.models.database import User

router = APIRouter(prefix="/users", tags=["users"])


async def get_or_create_user(db: AsyncSession, email: str, username: str = None) -> User:
    """
    Get existing user or create a new one if they don't exist.
    
    Args:
        db: Database session
        email: User's email address
        username: Optional username (defaults to email if not provided)
    
    Returns:
        User object
    """
    result = await db.execute(select(User).filter(User.email == email))
    user = result.scalar_one_or_none()
    
    if not user:
        # Create new user automatically
        user = User(
            email=email,
            username=username or email.split('@')[0]  # Use part before @ as username
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        print(f"✅ Created new user: {email}")
    
    return user


@router.get("/{email}", response_model=dict)
async def get_user_info(
    email: str,
    db: AsyncSession = Depends(get_db)
):
    """Get user information by email, creating account if needed."""
    user = await get_or_create_user(db, email)
    
    return {
        "email": user.email,
        "username": user.username,
        "created_at": user.created_at.isoformat() if user.created_at else None
    }


@router.post("/", response_model=dict)
async def create_user(
    user: UserCreate, 
    db: AsyncSession = Depends(get_db)
):
    """Create a new user."""
    result = await db.execute(select(User).filter(User.email == user.email))
    db_user = result.scalar_one_or_none()
    
    if db_user:
        return {
            "message": "User already exists",
            "user": {"email": db_user.email, "username": db_user.username}
        }
    
    new_user = User(email=user.email, username=user.username)
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return {
        "message": "User created",
        "user": {"email": new_user.email, "username": new_user.username}
    }
