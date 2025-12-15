"""
Chat interface component
"""
import streamlit as st
from components.navbar import render_navbar
from components.suggestions import render_suggestions
from components.messages import render_messages
from services import send_message_streaming, process_prompt


def render_chat_interface():
    """Render main chat interface."""
    render_navbar()
    st.title("Penny - Procurement Assistant")
    
    # Handle pending prompt (from suggestion click) - process immediately
    if st.session_state.get("pending_prompt"):
        prompt = st.session_state.pending_prompt
        st.session_state.pending_prompt = None
        process_prompt(prompt)
        st.stop()  # Stop execution to prevent further rendering
    
    # Check if we have messages
    has_messages = len(st.session_state.messages) > 0
    
    # Create a container for suggestions that can be cleared
    suggestions_container = st.empty()
    
    # If streaming, handle it first and don't show suggestions
    if st.session_state.get("stream_prompt"):
        prompt = st.session_state.stream_prompt
        st.session_state.stream_prompt = None
        suggestions_container.empty()  # Clear suggestions immediately
        
        # Show existing messages first
        render_messages()
        
        # Then stream the response
        with st.chat_message("assistant"):
            placeholder = st.empty()
            send_message_streaming(prompt, placeholder)
        st.rerun()
        st.stop()
    
    # Show suggestions or conversation
    if not has_messages:
        with suggestions_container.container():
            st.markdown("<br>" * 3, unsafe_allow_html=True)
            render_suggestions()
            st.markdown("<br>" * 2, unsafe_allow_html=True)
    else:
        suggestions_container.empty()  # Ensure suggestions are cleared
        render_messages()
    
    # Chat input
    if prompt := st.chat_input("Message Penny..."):
        process_prompt(prompt)
