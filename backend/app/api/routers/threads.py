"""
Thread management API routes.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.schemas.workflow import ThreadListResponse, ThreadResponse
from app.core.database import get_db
from app.models.database import Thread

router = APIRouter(prefix="/threads", tags=["threads"])


@router.get("/list/{user_email}", response_model=ThreadListResponse)
async def list_threads(
    user_email: str,
    db: AsyncSession = Depends(get_db)
):
    """List all threads for a user."""
    result = await db.execute(
        select(Thread)
        .filter(Thread.user_email == user_email)
        .order_by(Thread.updated_at.desc())
    )
    threads = result.scalars().all()
    
    return {
        "user_email": user_email,
        "threads": [
            {
                "thread_id": thread.thread_id,
                "first_message": thread.first_message,
                "created_at": thread.created_at.isoformat(),
                "updated_at": thread.updated_at.isoformat(),
                
            }
            for thread in threads
        ]
    }


@router.get("/{thread_id}/messages")
async def get_thread_messages(
    thread_id: str, 
    db: AsyncSession = Depends(get_db)
):
    """Get conversation history for a thread from LangGraph checkpoints."""
    from app.core.config import settings
    from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
    
    # Get thread to verify it exists
    result = await db.execute(select(Thread).filter(Thread.thread_id == thread_id))
    thread = result.scalar_one_or_none()
    
    if not thread:
        raise HTTPException(status_code=404, detail="Thread not found")
    
    # Get conversation history from LangGraph checkpoint
    try:
        async with AsyncPostgresSaver.from_conn_string(settings.LANGGRAPH_DB_URI) as checkpointer:
            config = {"configurable": {"thread_id": thread_id}}
            state = await checkpointer.aget(config)
            
            if state and state.values:
                messages = state.values.get("messages", [])
                
                # Format messages for frontend
                formatted_messages = []
                for msg in messages:
                    if hasattr(msg, 'type'):
                        if msg.type in ["human", "ai"]:
                            formatted_messages.append({
                                "role": "user" if msg.type == "human" else "assistant",
                                "content": msg.content,
                                "type": msg.type
                            })
                
                return {
                    "thread_id": thread_id,
                    "messages": formatted_messages
                }
            
            return {
                "thread_id": thread_id,
                "messages": []
            }
    
    except Exception as e:
        # If checkpoint doesn't exist, return empty messages
        return {
            "thread_id": thread_id,
            "messages": []
        }


@router.delete("/{thread_id}")
async def delete_thread(
    thread_id: str, 
    db: AsyncSession = Depends(get_db)
):
    """Delete a thread and its associated data."""
    try:
        # Get thread
        result = await db.execute(select(Thread).filter(Thread.thread_id == thread_id))
        thread = result.scalar_one_or_none()
        
        if not thread:
            raise HTTPException(status_code=404, detail="Thread not found")
        
        # Delete from database
        result = await db.execute(
            select(Thread).filter(Thread.thread_id == thread_id)
        )
        thread = result.scalar_one_or_none()
        
        if not thread:
            raise HTTPException(status_code=404, detail="Thread not found")
        
        await db.delete(thread)
        await db.commit()
        
        return {"message": "Thread deleted successfully", "thread_id": thread_id}
        
    except HTTPException:
        raise
    except Exception as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Error deleting thread: {str(e)}")


