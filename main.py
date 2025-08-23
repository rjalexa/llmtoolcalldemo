import requests
import json
from datetime import datetime
import os
import re


# Agent function to get current time
def get_current_time():
    """Agent tool that returns current time information"""
    now = datetime.now()
    return {
        "current_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "timezone": "Local Time",
        "day_of_week": now.strftime("%A"),
        "timestamp": int(now.timestamp()),
    }


# Agent function to perform basic math calculations
def calculate_math(expression):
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


def call_openrouter_with_tools(
    user_message, api_key, model="anthropic/claude-3-5-sonnet", max_iterations=5
):
    """
    Call OpenRouter API with tool calling capability
    Now supports multiple tool calls in sequence
    """
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    # Define the tools
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_current_time",
                "description": "Get the current time and date. ONLY use this when the user explicitly asks for the current time, what time it is right now, or needs to know the current time to make a decision about timing.",
                "parameters": {"type": "object", "properties": {}, "required": []},
            },
        },
        {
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
        },
    ]

    print(f"🤖 User: {user_message}")

    # Initialize messages
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Only use tools when they are truly necessary to answer the user's question. Do not use tools for general knowledge questions that don't require real-time information. When a question has multiple parts that require different tools, use all necessary tools to provide a complete answer.",
        },
        {"role": "user", "content": user_message},
    ]

    tool_call_count = 0
    iteration = 0

    # Continue until no more tool calls are needed or max iterations reached
    while iteration < max_iterations:
        iteration += 1

        # Prepare payload
        payload = {
            "model": model,
            "messages": messages,
            "tools": tools,
            "tool_choice": "auto",  # Let the model decide when to use tools
        }

        print(f"📡 Sending request to OpenRouter (iteration {iteration})...")

        # API call
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()

        data = response.json()
        message = data["choices"][0]["message"]

        # Check if the model wants to call a tool
        if message.get("tool_calls"):
            print(f"🔧 Model wants to call {len(message['tool_calls'])} tool(s)!")

            tool_calls = message["tool_calls"]

            # Add assistant message with tool calls to conversation
            messages.append(
                {
                    "role": "assistant",
                    "content": message.get("content"),
                    "tool_calls": tool_calls,
                }
            )

            # Execute each tool call
            for tool_call in tool_calls:
                tool_call_count += 1
                function_name = tool_call["function"]["name"]
                print(f"🛠️  Calling function #{tool_call_count}: {function_name}")

                if function_name == "get_current_time":
                    # Execute our Agent function
                    result = get_current_time()
                    print(f"⏰ Tool result: {result}")

                    # Add tool result to messages
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call["id"],
                            "content": json.dumps(result),
                        }
                    )

                elif function_name == "calculate_math":
                    # Extract the expression from the tool call arguments
                    args = json.loads(tool_call["function"]["arguments"])
                    expression = args.get("expression", "")

                    # Execute our Agent function
                    result = calculate_math(expression)
                    print(f"🧮 Tool result: {result}")

                    # Add tool result to messages
                    messages.append(
                        {
                            "role": "tool",
                            "tool_call_id": tool_call["id"],
                            "content": json.dumps(result),
                        }
                    )

            # Continue to next iteration to see if more tools are needed
            continue

        else:
            # No (more) tool calls needed, we have the final response
            if tool_call_count == 0:
                print("ℹ️  No tools were used")
            else:
                print(f"✅ Total tools called: {tool_call_count}")

            print(f"✅ Final Response: {message['content']}")
            return message["content"]

    print(f"⚠️  Max iterations ({max_iterations}) reached")
    return "Maximum iterations reached while processing tool calls"


def main():
    # You need to set your OpenRouter API key
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        print("❌ Please set OPENROUTER_API_KEY environment variable")
        print("   Example: export OPENROUTER_API_KEY='your-key-here'")
        return

    # Test different types of questions to demonstrate tool selection
    test_questions = [
        "Is it afternoon yet?",  # Should use time tool
        "Calculate 25% of 800",  # Should use math tool
        "Is there anything faster than the speed of light?",  # Should NOT use any tool
        "Divide the current year by the current month number",  # Should use both tools
    ]

    print("🚀 Testing OpenRouter Tool Calling with Multiple Tools Support\n" + "=" * 50)

    # You can test individual questions or all of them
    # For debugging, let's test just the problematic ones

    for i, question in enumerate(test_questions, 1):
        print(f"\n📝 Test {i}:")
        try:
            call_openrouter_with_tools(question, api_key)
        except Exception as e:
            print(f"❌ Error: {e}")

        print("-" * 50)


if __name__ == "__main__":
    main()
