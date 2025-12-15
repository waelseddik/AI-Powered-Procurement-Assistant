"""
Sidebar component
"""
import streamlit as st
from services import create_new_thread, load_thread


def render_sidebar():
    """Render sidebar with branding and conversation list."""
    with st.sidebar:
        # Custom logo header
        st.markdown("""
            <div class="sidebar-header">
                <div class="sidebar-logo">
                    <span style="font-size: 2rem;">💰</span>
                    <span>penny</span>
                </div>
                <div class="sidebar-tagline">procurement solved</div>
            </div>
        """, unsafe_allow_html=True)
        
        # New conversation button
        if st.button("✨ New Conversation", use_container_width=True, type="primary"):
            create_new_thread()
            st.rerun()
        
        st.divider()
        
        # Conversations list
        st.subheader("Recent Chats")
        
        if st.session_state.threads:
            for thread in st.session_state.threads:
                thread_id = thread.get("thread_id")
                first_message = thread.get("first_message", "New conversation")
                is_favorite = thread.get("is_favorite", False)
                
                # Format display text
                display_text = first_message[:42] + "..." if len(first_message) > 42 else first_message
                button_type = "primary" if thread_id == st.session_state.current_thread_id else "secondary"
                icon = "⭐ " if is_favorite else "💬 "
                
                if st.button(
                    f"{icon}{display_text}",
                    key=f"thread_{thread_id}",
                    use_container_width=True,
                    type=button_type
                ):
                    load_thread(thread_id)
                    st.rerun()
        else:
            st.markdown("""
                <div style="padding: 2rem 1rem; text-align: center; color: #BDC3C7;">
                    <p style="margin: 0; font-size: 0.9rem;">No conversations yet</p>
                    <p style="margin: 0.5rem 0 0 0; font-size: 0.8rem;">Click "New Conversation" to start!</p>
                </div>
            """, unsafe_allow_html=True)
        
        # User info footer
        st.markdown("<div style='flex-grow: 1; min-height: 2rem;'></div>", unsafe_allow_html=True)
        st.divider()
        
        email = st.session_state.user_email
        username = email.split('@')[0]
        domain = email.split('@')[1] if '@' in email else 'user'
        
        st.markdown(f"""
            <div class="user-info">
                <div class="user-avatar">👤</div>
                <div style="flex: 1; overflow: hidden;">
                    <div style="color: #ECF0F1; font-weight: 500; font-size: 0.9rem; overflow: hidden; text-overflow: ellipsis;">
                        {username}
                    </div>
                    <div style="color: #95a5a6; font-size: 0.75rem;">
                        @{domain}
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
