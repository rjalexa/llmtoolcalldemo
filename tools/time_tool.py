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
            "description": """Get current date and time information for the user's local timezone.
            
WHEN TO USE:
- User asks for current time: "What time is it?", "What's the time right now?"
- User needs current date: "What day is it today?", "What's today's date?"
- User needs time for decision-making: "Am I late for my 3pm meeting?", "Should I eat lunch now?"
- User asks about day of week: "What day of the week is it?"
- User needs timestamp for calculations or logging purposes

DO NOT USE FOR:
- Time in other timezones: "What time is it in Tokyo?"
- Historical time questions: "What time was it 2 hours ago?"
- Future time calculations: "What time will it be in 3 hours?"
- Time format conversions that don't need current time
- General time-related questions: "How many minutes in an hour?"
- Scheduling questions that don't require knowing current time

RETURNS:
- current_time: Human-readable datetime in YYYY-MM-DD HH:MM:SS format
- timezone: String indicating "Local Time" (system timezone)
- day_of_week: Full day name (e.g., "Monday", "Tuesday")
- timestamp: Unix epoch seconds (integer) for calculations

Use 'current_time' for displaying to users in conversational responses. Use 'day_of_week' when user asks about the day. Use 'timestamp' for any time-based calculations or comparisons.""",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    }
