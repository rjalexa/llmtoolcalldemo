import requests
import json
from datetime import datetime
import os

# Mock function to get current time
def get_current_time():
    """Mock tool that returns current time information"""
    now = datetime.now()
    return {
        "current_time": now.strftime("%Y-%m-%d %H:%M:%S"),
        "timezone": "Local Time",
        "day_of_week": now.strftime("%A"),
        "timestamp": int(now.timestamp())
    }

def call_openrouter_with_tools(user_message, api_key, model="anthropic/claude-3-5-sonnet"):
    """
    Call OpenRouter API with tool calling capability
    """
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    # Define the tool/function
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_current_time",
                "description": "Get the current time and date. ONLY use this when the user explicitly asks for the current time, what time it is right now, or needs to know the current time to make a decision about timing.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": []
                }
            }
        }
    ]
    
    # Initial request
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system", 
                "content": "You are a helpful assistant. Only use tools when they are truly necessary to answer the user's question. Do not use tools for general knowledge questions that don't require real-time information."
            },
            {"role": "user", "content": user_message}
        ],
        "tools": tools,
        "tool_choice": "auto"  # Let the model decide when to use tools
    }
    
    print(f"🤖 User: {user_message}")
    print("📡 Sending request to OpenRouter...")
    
    # First API call
    response = requests.post(url, headers=headers, json=payload)
    response.raise_for_status()
    
    data = response.json()
    message = data["choices"][0]["message"]
    
    # Check if the model wants to call a tool
    if message.get("tool_calls"):
        print("🔧 Model wants to call a tool!")
        
        tool_calls = message["tool_calls"]
        messages = [
            {"role": "user", "content": user_message},
            {"role": "assistant", "content": None, "tool_calls": tool_calls}
        ]
        
        # Execute each tool call
        for tool_call in tool_calls:
            function_name = tool_call["function"]["name"]
            print(f"🛠️  Calling function: {function_name}")
            
            if function_name == "get_current_time":
                # Execute our mock function
                result = get_current_time()
                print(f"⏰ Tool result: {result}")
                
                # Add tool result to messages
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "content": json.dumps(result)
                })
        
        # Second API call with tool results
        payload["messages"] = messages
        print("📡 Sending follow-up request with tool results...")
        
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        
        final_data = response.json()
        final_response = final_data["choices"][0]["message"]["content"]
        
        print(f"✅ Final Response: {final_response}")
        return final_response
        
    else:
        # No tool calls needed
        print("ℹ️  No tools were used")
        print(f"✅ Response: {message['content']}")
        return message["content"]

def main():
    # You need to set your OpenRouter API key
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    if not api_key:
        print("❌ Please set OPENROUTER_API_KEY environment variable")
        print("   Example: export OPENROUTER_API_KEY='your-key-here'")
        return
    
    # Test different types of questions
    test_questions = [
        "What time is it right now?",           # Should use tool
        "Should I have lunch now?",             # Should use tool
        "Is it morning or afternoon?",          # Should use tool
        "Tell me about Python programming",     # Should NOT use tool
        "What's 2 + 2?",                       # Should NOT use tool
    ]
    
    print("🚀 Testing OpenRouter Tool Calling\n" + "="*50)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n📝 Test {i}:")
        try:
            call_openrouter_with_tools(question, api_key)
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("-" * 50)

if __name__ == "__main__":
    main()
