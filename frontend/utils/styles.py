"""
Styling utilities for Penny Frontend
"""
import streamlit as st


def apply_custom_styles():
    """Apply Penny-branded CSS styles with modern design."""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        * {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Hide Streamlit branding but keep sidebar toggle */
        #MainMenu, footer {visibility: hidden;}
        
        /* Keep header toolbar visible for sidebar toggle */
        header {
            visibility: visible !important;
            background: transparent !important;
            z-index: 1001 !important;
            top: 0 !important;
        }
        
        /* Streamlit toolbar styling */
        [data-testid="stToolbar"] {
            background: transparent !important;
            z-index: 1001 !important;
        }
        
        /* Style the sidebar toggle button */
        [data-testid="collapsedControl"] {
            background: #FFA500 !important;
            color: #ffffff !important;
            border-radius: 8px !important;
            top: 12px !important;
            left: 12px !important;
            z-index: 1001 !important;
            padding: 8px 12px !important;
            box-shadow: 0 2px 8px rgba(255, 165, 0, 0.3) !important;
        }
        
        [data-testid="collapsedControl"]:hover {
            background: #FF8C00 !important;
            color: #ffffff !important;
            box-shadow: 0 4px 12px rgba(255, 165, 0, 0.5) !important;
        }
        
        /* Hide the expand/collapse button inside sidebar when expanded */
        [data-testid="stSidebarNav"] {
            display: none;
        }
        
        /* Main container */
        .main {
            background: #ffffff;
            padding: 0;
            padding-top: 60px;
        }
        
        /* Top Navbar */
        .navbar {
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            height: 60px;
            background: #2C3E50;
            z-index: 1000;
            display: flex;
            align-items: center;
            padding: 0 2rem;
            padding-left: 80px; /* Space for sidebar toggle when collapsed */
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            border-bottom: 3px solid #FFA500;
            transition: padding-left 0.3s ease;
        }
        
        /* Navbar content container */
        .navbar > div {
            display: flex;
            align-items: center;
            width: 100%;
        }
        
        .navbar-brand {
            color: #ffffff;
            font-size: 1.5rem;
            font-weight: 700;
            letter-spacing: -0.5px;
        }
        
        .navbar-tagline {
            color: #FFA500;
            font-size: 0.9rem;
            font-weight: 500;
            padding-left: 0.75rem;
            margin-left: 0.75rem;
            border-left: 2px solid rgba(255, 165, 0, 0.3);
        }
        
        /* Sidebar - Penny Navy Theme */
        [data-testid="stSidebar"] {
            background: #2C3E50;
            border-right: 3px solid #FFA500;
            padding-top: 60px;
            z-index: 999;
        }
        
        /* Adjust sidebar content position */
        [data-testid="stSidebar"] > div:first-child {
            padding-top: 0;
            margin-top: 0;
        }
        
        .sidebar-header {
            padding: 1.5rem 1rem;
            background: linear-gradient(135deg, #34495E 0%, #2C3E50 100%);
            margin-bottom: 1rem;
            border-bottom: 2px solid rgba(255, 165, 0, 0.2);
        }
        
        .sidebar-logo {
            color: #ffffff;
            font-size: 1.4rem;
            font-weight: 700;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        
        .sidebar-tagline {
            color: #BDC3C7;
            font-size: 0.8rem;
            margin-top: 0.25rem;
        }
        
        /* Hide default title/caption */
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] .caption {
            display: none;
        }
        
        /* New Chat Button - Orange Gradient */
        [data-testid="stSidebar"] button[kind="primary"] {
            background: linear-gradient(135deg, #FFA500 0%, #FF8C00 100%);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            font-weight: 600;
            font-size: 0.95rem;
            transition: all 0.2s ease;
            box-shadow: 0 4px 12px rgba(255, 165, 0, 0.3);
            margin: 0 0.75rem 1rem 0.75rem;
        }
        
        [data-testid="stSidebar"] button[kind="primary"]:hover {
            background: linear-gradient(135deg, #FF8C00 0%, #FF7F00 100%);
            transform: translateY(-2px);
            box-shadow: 0 6px 16px rgba(255, 165, 0, 0.4);
        }
        
        /* Section Headers */
        [data-testid="stSidebar"] h2 {
            color: #BDC3C7;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
            padding: 0.5rem 1rem;
            margin: 0.5rem 0;
        }
        
        /* Thread List Buttons */
        [data-testid="stSidebar"] button[kind="secondary"] {
            background: rgba(255, 255, 255, 0.05);
            color: #ECF0F1;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 8px;
            padding: 0.7rem 1rem;
            margin: 0.25rem 0.75rem;
            transition: all 0.2s ease;
            text-align: left;
            font-size: 0.9rem;
            font-weight: 400;
        }
        
        [data-testid="stSidebar"] button[kind="secondary"]:hover {
            background: rgba(255, 165, 0, 0.1);
            border-color: rgba(255, 165, 0, 0.4);
            transform: translateX(4px);
            color: #FFA500;
        }
        
        /* Active Thread */
        [data-testid="stSidebar"] button[kind="primary"]:not(:first-of-type) {
            background: rgba(255, 165, 0, 0.15);
            border: 1px solid #FFA500;
            color: #FFA500;
            box-shadow: none;
            margin: 0.25rem 0.75rem;
        }
        
        /* Main Title */
        .main h1 {
            color: #2C3E50;
            font-size: 2.5rem;
            font-weight: 700;
            text-align: center;
            margin-bottom: 2rem;
            padding-top: 1rem;
        }
        
        /* Chat Messages */
        [data-testid="stChatMessage"] {
            background: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 12px;
            padding: 1.2rem;
            margin: 1rem 0;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            color: #2C3E50;
        }

        [data-testid="stChatMessage"] p {
            color: #2C3E50;
        }
        
        [data-testid="stChatMessage"][data-testid*="user"] {
            background: linear-gradient(135deg, rgba(255, 165, 0, 0.08) 0%, rgba(255, 140, 0, 0.08) 100%);
            border-color: rgba(255, 165, 0, 0.3);
        }
        
        [data-testid="stChatMessage"][data-testid*="assistant"] {
            background: #ffffff;
            border-color: #e9ecef;
        }
        
        /* Chat Input */
        [data-testid="stChatInput"] > div {
            border: 2px solid #e9ecef;
            border-radius: 12px;
            transition: all 0.2s ease;
        }
        
        [data-testid="stChatInput"] > div:focus-within {
            border-color: #FFA500;
            box-shadow: 0 0 0 3px rgba(255, 165, 0, 0.1);
        }
        
        [data-testid="stChatInput"] input {
            color: #2C3E50;
        }
        
        [data-testid="stChatInput"] input::placeholder {
            color: #95a5a6;
        }
        
        /* Suggestions */
        .suggestion-header {
            color: #2C3E50;
            font-size: 1.8rem;
            font-weight: 700;
            text-align: center;
            margin: 3rem 0 0.5rem 0;
        }
        
        .suggestion-subheader {
            color: #7f8c8d;
            text-align: center;
            margin-bottom: 2rem;
            font-size: 1rem;
        }
        
        .stButton button {
            background: #ffffff;
            color: #2C3E50;
            border: 2px solid #e9ecef;
            border-radius: 12px;
            padding: 1.2rem;
            font-size: 0.95rem;
            transition: all 0.2s ease;
            text-align: left;
            font-weight: 500;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }
        
        .stButton button:hover {
            background: #fff9f0;
            border-color: #FFA500;
            transform: translateY(-2px);
            box-shadow: 0 4px 16px rgba(255, 165, 0, 0.2);
        }
        
        /* Alerts */
        .stAlert {
            background: #f8f9fa;
            border-radius: 10px;
            border-left: 4px solid;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }
        
        .stSuccess { border-left-color: #27ae60; }
        .stInfo { border-left-color: #FFA500; }
        
        /* Expander */
        .streamlit-expanderHeader {
            background: #f8f9fa;
            border-radius: 8px;
            color: #2C3E50;
            font-weight: 500;
        }
        
        /* Scrollbar */
        ::-webkit-scrollbar { width: 10px; }
        ::-webkit-scrollbar-track { background: rgba(255, 165, 0, 0.05); }
        ::-webkit-scrollbar-thumb { background: rgba(255, 165, 0, 0.4); border-radius: 5px; }
        ::-webkit-scrollbar-thumb:hover { background: rgba(255, 165, 0, 0.6); }
        
        /* User Info */
        .user-info {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            color: #BDC3C7;
            font-size: 0.85rem;
        }
        
        .user-avatar {
            width: 32px;
            height: 32px;
            border-radius: 50%;
            background: linear-gradient(135deg, #FFA500 0%, #FF8C00 100%);
            display: flex;
            align-items: center;
            justify-content: center;
        }
    </style>
    """, unsafe_allow_html=True)
