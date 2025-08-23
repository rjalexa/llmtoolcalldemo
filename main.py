import requests
import json
import os
from typing import List, Dict, Any, Optional
from tools.time_tool import get_current_time, get_time_tool_definition
from tools.math_tool import calculate_math, get_math_tool_definition


def call_openrouter_with_tools(
    user_message: str,
    api_key: str,
    model: str = "anthropic/claude-3-5-sonnet",
    max_iterations: int = 5
) -> str:
    """
    Call OpenRouter API with tool calling capability
    Now supports multiple tool calls in sequence
    """
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    # Define the tools
    tools = [
        get_time_tool_definition(),
        get_math_tool_definition(),
    ]

    print(f"🤖 User: {user_message}")

    # Initialize messages
    messages: List[Dict[str, Any]] = [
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
        payload: Dict[str, Any] = {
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


def main() -> None:
    # You need to set your OpenRouter API key
    api_key: Optional[str] = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        print("❌ Please set OPENROUTER_API_KEY environment variable")
        print("   Example: export OPENROUTER_API_KEY='your-key-here'")
        return

    # Test different types of questions to demonstrate tool selection
    test_questions: List[str] = [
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
