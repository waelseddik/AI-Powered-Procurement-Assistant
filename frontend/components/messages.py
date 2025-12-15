"""
Messages component for rendering conversation
"""
import streamlit as st
import json


def render_messages():
    """Render all conversation messages."""
    for message in st.session_state.messages:
        role = message["role"]
        content = message["content"]
        
        with st.chat_message(role, avatar="👤" if role == "user" else "🤖"):
            st.markdown(content)
            
            # Show tool usage details for assistant messages
            if role == "assistant" and message.get("tool_calls"):
                with st.expander("🔧 Tool usage details", expanded=False):
                    for tool_call in message.get("tool_calls", []):
                        st.code(
                            f"Tool: {tool_call['name']}\nArguments: {json.dumps(tool_call['args'], indent=2)}",
                            language="json"
                        )
