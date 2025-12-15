"""
API service for communicating with Penny backend
"""
import requests
import json
import streamlit as st
from datetime import datetime
from config import API_BASE_URL


def fetch_threads():
    """Fetch all conversation threads for the current user."""
    try:
        response = requests.get(
            f"{API_BASE_URL}/threads/list/{st.session_state.user_email}"
        )
        if response.status_code == 200:
            data = response.json()
            st.session_state.threads = data.get("threads", [])
    except Exception as e:
        st.error(f"❌ Error fetching threads: {e}")


def send_message_streaming(message: str, placeholder):
    """Send message to backend and stream the response."""
    import uuid
    
    if not st.session_state.current_thread_id:
        st.session_state.current_thread_id = str(uuid.uuid4())
    
    payload = {
        "message": message,
        "thread_id": st.session_state.current_thread_id,
        "user_email": st.session_state.user_email
    }
    
    full_response = ""
    tool_calls = []
    tool_results = []
    
    try:
        with requests.post(
            f"{API_BASE_URL}/chatbot/chat/stream",
            json=payload,
            stream=True,
            timeout=120
        ) as response:
            if response.status_code != 200:
                placeholder.error(f"❌ Error: {response.status_code}")
                return
            
            for line in response.iter_lines():
                if not line:
                    continue
                    
                line = line.decode('utf-8')
                if not line.startswith('data: '):
                    continue
                    
                data_str = line[6:]
                
                try:
                    event = json.loads(data_str)
                    event_type = event.get('type')
                    
                    if event_type == 'tool_call':
                        tool_calls.append({
                            'name': event.get('tool_name'),
                            'args': event.get('tool_args')
                        })
                        placeholder.info(f"🔧 Using tool: **{event.get('tool_name')}**")
                    
                    elif event_type == 'tool_result':
                        tool_results.append(event.get('result'))
                        placeholder.success(f"✅ Tool completed: **{event.get('tool_name')}**")
                    
                    elif event_type == 'ai_message':
                        full_response = event.get('content', '')
                        placeholder.markdown(full_response)
                    
                    elif event_type == 'complete':
                        break
                    
                    elif event_type == 'error':
                        placeholder.error(f"❌ Error: {event.get('error')}")
                        return
                
                except json.JSONDecodeError:
                    continue
        
        # Save message to session
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_response,
            "timestamp": datetime.now(),
            "tool_calls": tool_calls,
            "tool_results": tool_results
        })
        
        fetch_threads()
    
    except Exception as e:
        placeholder.error(f"❌ Error communicating with backend: {e}")


def load_thread_messages(thread_id: str):
    """Load conversation history for a specific thread."""
    try:
        response = requests.get(f"{API_BASE_URL}/threads/{thread_id}/messages")
        if response.status_code == 200:
            data = response.json()
            messages = data.get("messages", [])
            
            return [
                {
                    "role": msg["role"],
                    "content": msg["content"],
                    "timestamp": datetime.now()
                }
                for msg in messages
            ]
        else:
            return []
    except Exception as e:
        st.error(f"❌ Error loading conversation: {e}")
        return []
