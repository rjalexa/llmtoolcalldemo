import re
from typing import Dict, Union


def calculate_math(expression: str) -> Dict[str, Union[str, float, int]]:
    """
    Agent tool that performs basic math calculations.
    ONLY use this when the user explicitly asks for mathematical calculations.
    Supports basic operations: +, -, *, /, and parentheses.
    Returns the result of the calculation or an error message.
    """
    try:
        # Remove whitespace
        expression = expression.replace(" ", "")

        # Validate expression contains only allowed characters
        if not re.match(r"^[0-9+\-*/().]+$", expression):
            return {
                "error": "Invalid characters in expression. Only numbers and +,-,*,/,() allowed.",
                "expression": expression,
            }

        # Check for division by zero
        if re.search(r"/0(?!\d)", expression):
            return {
                "error": "Division by zero is not allowed",
                "expression": expression,
            }

        # Evaluate the expression
        result = eval(expression)

        return {"expression": expression, "result": result, "status": "success"}
    except ZeroDivisionError:
        return {"error": "Division by zero is not allowed", "expression": expression}
    except Exception as e:
        return {
            "error": f"Invalid mathematical expression: {str(e)}",
            "expression": expression,
        }


def get_math_tool_definition() -> Dict[str, Union[str, Dict]]:
    """Return the tool definition for OpenRouter API"""
    return {
        "type": "function",
        "function": {
            "name": "calculate_math",
            "description": "Perform basic mathematical calculations. ONLY use this when the user explicitly asks for mathematical operations like addition, subtraction, multiplication, division, or to calculate a specific numerical expression. Do NOT use for general math concepts or word problems that don't require direct calculation.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to calculate (e.g., '2+2', '15*3', '(10+5)/3')",
                    }
                },
                "required": ["expression"],
            },
        },
    }
