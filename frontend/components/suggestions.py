"""
Suggestions component for starter messages
"""
import streamlit as st
from config import STARTER_MESSAGES


def render_suggestions():
    """Render starter message suggestions for new users."""
    st.markdown('<div class="suggestion-header">What can I help with?</div>', unsafe_allow_html=True)
    st.markdown('<div class="suggestion-subheader">Get started with procurement insights</div>', unsafe_allow_html=True)
    
    cols = st.columns(2, gap="medium")
    for idx, suggestion in enumerate(STARTER_MESSAGES):
        with cols[idx % 2]:
            if st.button(f"💡 {suggestion}", key=f"suggestion_{idx}", use_container_width=True):
                st.session_state.pending_prompt = suggestion
                st.rerun()
