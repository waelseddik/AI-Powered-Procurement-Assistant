"""
Navbar component
"""
import streamlit as st


def render_navbar():
    """Render top navigation bar with branding."""
    st.markdown("""
        <div class="navbar">
            <span class="navbar-brand">penny</span>
            <span class="navbar-tagline">procurement solved</span>
        </div>
    """, unsafe_allow_html=True)
