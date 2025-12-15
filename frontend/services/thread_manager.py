"""
Thread management service
"""
import streamlit as st
import uuid
from services.api import load_thread_messages


def create_new_thread():
    """Create a new conversation thread."""
    st.session_state.current_thread_id = str(uuid.uuid4())
    st.session_state.messages = []


def load_thread(thread_id: str):
    """Load conversation history for a specific thread."""
    st.session_state.current_thread_id = thread_id
    st.session_state.messages = load_thread_messages(thread_id)


def process_prompt(prompt: str):
    """Process user prompt and prepare for streaming."""
    from datetime import datetime
    
    if not prompt:
        return
    
    st.session_state.messages.append({
        "role": "user",
        "content": prompt,
        "timestamp": datetime.now()
    })
    
    st.session_state.stream_prompt = prompt
    st.rerun()
