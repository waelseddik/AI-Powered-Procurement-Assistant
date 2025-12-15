"""
Penny - Procurement Assistant Chatbot
Main application entry point
"""
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Penny - Procurement Solved",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import modules
from utils import apply_custom_styles, init_session_state
from components import render_sidebar, render_chat_interface
from services import fetch_threads


def main():
    """Main application entry point."""
    # Apply styling
    apply_custom_styles()
    
    # Initialize session state
    init_session_state()
    
    # Fetch threads on first load
    if not st.session_state.threads:
        fetch_threads()
    
    # Render UI components
    render_sidebar()
    render_chat_interface()


if __name__ == "__main__":
    main()
