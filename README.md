Just export your Openrouter API key to an environment variable
called OPENROUTER_API_KEY, use uv to install request and then run main.py

Why Two API Calls Are Needed
The two API calls represent a fundamental separation of responsibilities in LLM tool calling:
Call 1 - Intent Analysis & Tool Selection:

The LLM reads your user message ("What time is it?")
It analyzes the semantic meaning and intent
It compares this against your tool descriptions to find matches
It decides: "This user wants current time info, and I have a get_current_time tool that can provide that"
It returns a tool call request (not a final answer)

Call 2 - Response Generation:

After you execute the actual function and return results
The LLM takes those concrete results and crafts a natural, conversational response
It synthesizes the raw data into human-friendly text

The Cognitive Process
Think of it like asking a human assistant who has access to various tools:

Understanding: "The user wants to know the time"
Tool Selection: "I need to check my clock for this"
Tool Execution: [You run the actual function]
Response Crafting: "It's currently 2:30 PM on Tuesday, January 23rd"

The LLM can't execute Python functions directly - it can only reason about when to use them and interpret their results. This separation allows the LLM to be the "brain" while your code handles the actual tool execution, creating a powerful and flexible system.
Your example perfectly demonstrates this cognitive flow from intent recognition to tool selection to final response generation.