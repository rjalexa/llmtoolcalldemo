from datetime import datetime
from typing import Dict, Union


def get_current_time() -> Dict[str, Union[str, int]]:
    """Agent tool that returns current time information"""
    now = datetime.now()
    return {
        "current_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "timezone": "Local Time",
        "day_of_week": now.strftime("%A"),
        "timestamp": int(now.timestamp()),
    }


def get_time_tool_definition() -> Dict[str, Union[str, Dict]]:
    """Return the tool definition for OpenRouter API"""
    return {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get the current time and date. ONLY use this when the user explicitly asks for the current time, what time it is right now, or needs to know the current time to make a decision about timing.",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    }
