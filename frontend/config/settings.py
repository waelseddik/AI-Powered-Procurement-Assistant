"""
Configuration settings for Penny Frontend
"""
import os

# API Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

# User Settings
DEFAULT_USER_EMAIL = "wael.seddik@gmail.com"

# Starter Messages
STARTER_MESSAGES = [
    "How many purchase orders were created in 2014?",
    "Show me the top 10 suppliers by total spend",
    "What are the most common acquisition types?",
    "List all departments and their total purchase amounts",
]

# Penny Brand Colors
BRAND_COLORS = {
    "navy": "#2C3E50",
    "dark_navy": "#34495E",
    "orange": "#FFA500",
    "dark_orange": "#FF8C00",
    "light_gray": "#BDC3C7",
    "white": "#ffffff",
    "light_bg": "#f8f9fa",
}
