"""Utility functions for session state management"""
import streamlit as st
from config import DEFAULT_USER_EMAIL


def init_session_state():
    """Initialize all session state variables."""
    defaults = {
        "messages": [],
        "current_thread_id": None,
        "threads": [],
        "user_email": DEFAULT_USER_EMAIL,
        "pending_prompt": None,
        "stream_prompt": None
    }
    
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
