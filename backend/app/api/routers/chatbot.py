"""
Chatbot API routes - MongoDB query chatbot.
"""
import json
import uuid
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from app.core.database import get_db
from app.core.config import settings
from app.models.database import User, Thread
from app.api.routers.users import get_or_create_user
from app.services.chatbot_agent import get_chatbot_agent
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from langchain_core.messages import HumanMessage
from app.schemas.workflow import ChatRequest

router = APIRouter(prefix="/chatbot", tags=["chatbot"])



@router.post("/chat/stream")
async def chat_stream(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Send a message to the chatbot with streaming response.
    
    The thread_id must always be provided in the request.
    - If the thread_id doesn't exist in the database, a new thread is created
    - If the thread_id exists, the conversation continues
    """
    
    # NO AUTHENTICATION - as requested
    # Use user_email from request or default
    user_email = request.user_email or "default@user.com"
    
    # Get or create user
    user = await get_or_create_user(db, user_email)
    
    # Check if thread exists in database
    result = await db.execute(select(Thread).filter(Thread.thread_id == request.thread_id))
    thread = result.scalar_one_or_none()
    
    if thread:
        # Existing thread - update timestamp
        thread.updated_at = datetime.utcnow()
    else:
        # New thread - create it with the provided thread_id
        thread = Thread(
            thread_id=request.thread_id,
            user_email=user_email,
            first_message=request.message
        )
        db.add(thread)
    
    await db.commit()
    
    config = {"configurable": {"thread_id": request.thread_id}}
    
    async def stream_generator():
        try:
            # AsyncPostgresSaver expects a psycopg connection string, not sqlalchemy
            pg_conn_string = settings.LANGGRAPH_DB_URI.replace("postgresql+asyncpg://", "postgresql://")
            async with AsyncPostgresSaver.from_conn_string(pg_conn_string) as checkpointer:
                agent = get_chatbot_agent(checkpointer)
                
                # Track seen message IDs to avoid duplicates
                seen_message_ids = set()
                
                # Stream agent execution with ALL events
                async for event in agent.astream(
                    {"messages": [HumanMessage(content=request.message)]},
                    config=config,
                    stream_mode="values"
                ):
                    # Get the messages from the event
                    messages = event.get("messages", [])
                    if not messages:
                        continue
                    
                    # Process only the last message if we haven't seen it
                    last_message = messages[-1]
                    msg_id = last_message.id if hasattr(last_message, 'id') else None
                    
                    # Skip if we've already processed this message
                    if msg_id and msg_id in seen_message_ids:
                        continue
                    
                    # Mark as seen
                    if msg_id:
                        seen_message_ids.add(msg_id)
                    
                    # Handle different message types
                    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
                        # AI is calling tools
                        for tool_call in last_message.tool_calls:
                            tool_data = {
                                'type': 'tool_call',
                                'tool_name': tool_call.get('name', 'unknown'),
                                'tool_args': tool_call.get('args', {}),
                                'step': 'Calling tool'
                            }
                            yield f"data: {json.dumps(tool_data)}\n\n"
                    
                    elif last_message.type == "tool":
                        # Tool result
                        tool_result = {
                            'type': 'tool_result',
                            'tool_name': last_message.name,
                            'result': last_message.content[:500] if isinstance(last_message.content, str) else str(last_message.content)[:500],
                            'step': 'Tool completed'
                        }
                        yield f"data: {json.dumps(tool_result)}\n\n"
                    
                    elif last_message.type == "ai" and last_message.content:
                        # AI response
                        content = last_message.content
                        if isinstance(content, str):
                            ai_data = {
                                'type': 'ai_message',
                                'content': content,
                                'step': 'AI response'
                            }
                            yield f"data: {json.dumps(ai_data)}\n\n"
                
                # Send completion
                yield f"data: {json.dumps({'type': 'complete', 'message': 'Response complete'})}\n\n"
            
        except Exception as e:
            print(f"Error: {e}")
            import traceback
            traceback.print_exc()
            yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"
    
    return StreamingResponse(
        stream_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )


@router.get("/health")
async def chatbot_health():
    """Health check for chatbot service."""
    return {"status": "healthy", "message": "Chatbot service is ready"}

