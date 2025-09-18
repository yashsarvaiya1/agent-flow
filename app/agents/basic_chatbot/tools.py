# agents/basic_chatbot/tools.py
from langchain_core.tools import tool

@tool
def get_weather(location: str) -> str:
    """Get current weather for a specific location."""
    return f"It's 22°C and sunny in {location} today with light winds"

@tool
def calculate(expression: str) -> str:
    """Calculate mathematical expressions like 2+2, 5*3, etc."""
    try:
        result = eval(expression)
        return f"The answer is {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"
