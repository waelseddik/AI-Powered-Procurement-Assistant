"""
Main FastAPI application entry point.
"""
import sys
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from app.core.config import settings
from app.core.database import init_db, close_db
from app.api.routers import users, threads, chatbot
from app.services.chatbot_agent import initialize_chatbot


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events."""
    # Startup
    print("🚀 Starting up...")
    
    # Initialize database tables (in production, use Alembic migrations instead)
    try:
        await init_db()
        print("✅ Database tables initialized")
    except Exception as e:
        print(f"⚠️ Database initialization warning: {e}")
    
    # Initialize LangGraph checkpoint tables
    try:
        # AsyncPostgresSaver expects a psycopg connection string, not sqlalchemy
        # We need to convert postgresql+asyncpg://... to postgresql://...
        pg_conn_string = settings.LANGGRAPH_DB_URI.replace("postgresql+asyncpg://", "postgresql://")
        async with AsyncPostgresSaver.from_conn_string(pg_conn_string) as checkpointer:
            await checkpointer.setup()
        print("✅ PostgreSQL checkpoint tables initialized")
    except Exception as e:
        print(f"⚠️ PostgreSQL checkpoint initialization warning: {e}")

    
    # Initialize MongoDB Chatbot
    try:
        num_tools = initialize_chatbot()
        print(f"✅ MongoDB Chatbot initialized with {num_tools} tools")
    except Exception as e:
        print(f"⚠️ MongoDB Chatbot initialization warning: {e}")
    
    yield  # Application runs here
    
    # Shutdown
    print("🔴 Shutting down...")
    await close_db()
    print("✅ Database connections closed")



# Create FastAPI app
app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users.router)
app.include_router(threads.router)
app.include_router(chatbot.router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Welcome to Talan Garage API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD
    )
