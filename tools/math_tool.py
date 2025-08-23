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
            "description": """Perform basic mathematical calculations with support for standard arithmetic operations.
            
WHEN TO USE:
- User asks for direct calculations: "What is 25 * 4?", "Calculate 100 / 3", "What's 2 + 2?"
- User needs to evaluate mathematical expressions: "Solve (15 + 5) * 2", "Calculate 10% of 200"
- User requests computation of formulas: "What's the result of 3.14 * 5^2?"
- User needs numerical results for decision-making: "If I buy 3 items at $15 each, what's the total?"

DO NOT USE FOR:
- General math concepts or theory questions: "What is calculus?"
- Word problems that require interpretation: "If a train travels at 60mph..."
- Math homework explanations that don't need actual computation
- Questions about mathematical methods or approaches
- Unit conversions (unless purely numerical)

SUPPORTED OPERATIONS:
- Basic arithmetic: +, -, *, /
- Parentheses for order of operations: ()
- Decimal numbers: 3.14, 0.5, etc.
- Negative numbers: -5, -3.2

RETURNS:
- expression: The mathematical expression that was evaluated
- result: The numerical result (float or int)
- status: "success" when calculation succeeds
- error: Error message when calculation fails (division by zero, invalid syntax, etc.)

Use 'result' field for displaying the answer to users. Check 'error' field first to handle calculation failures gracefully.""",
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
