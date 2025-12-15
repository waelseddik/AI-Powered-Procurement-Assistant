"""
Utility functions for the application.
"""
import json
import re as regex_module
from typing import Tuple, Dict, Any


def extract_json_from_response(response_content: str) -> Tuple[bool, Dict[str, Any]]:
    """
    Extract JSON from ```json ... ``` blocks in markdown.
    
    Args:
        response_content: The response content containing markdown with JSON blocks
        
    Returns:
        Tuple of (has_json: bool, parsed_data: dict)
    """
    # Look for ```json blocks
    json_pattern = r'```json\s*(.*?)\s*```'
    match = regex_module.search(json_pattern, response_content, regex_module.DOTALL)
    
    if match:
        try:
            json_str = match.group(1).strip()
            parsed_data = json.loads(json_str)
            return True, parsed_data
        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
            return False, {}
    
    return False, {}
