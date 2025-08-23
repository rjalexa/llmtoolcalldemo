Just export your Openrouter API key to an environment variable
called OPENROUTER_API_KEY, use uv to install request and then run main.py

# Why Two API Calls Are Needed

The two API calls represent a fundamental separation of responsibilities in LLM tool calling:

## Call 1 - Intent Analysis & Tool Selection:

The LLM reads your user message ("What time is it?")
It analyzes the semantic meaning and intent
It compares this against your tool descriptions to find matches
It decides: "This user wants current time info, and I have a get_current_time tool that can provide that"
It returns a tool call request (not a final answer)

## Call 2 - Response Generation:

After you execute the actual function and return results
The LLM takes those concrete results and crafts a natural, conversational response
It synthesizes the raw data into human-friendly text

The Cognitive Process analogy:

Think of it like asking a human assistant who has access to various tools:

Understanding: "The user wants to know the time"
Tool Selection: "I need to check my clock for this"
Tool Execution: [You run the actual function]
Response Crafting: "It's currently 2:30 PM on Tuesday, January 23rd"

# Crafting Effective Tool Descriptions and Response Structures

## Tool Description Essentials

A good tool description must include:

1. **Clear purpose** - What the tool does in one sentence
2. **Usage conditions** - When to use it (and critically, when NOT to)
3. **Return structure** - What fields are returned and their meaning
4. **Field usage guidance** - Which fields to use for different response types

**Template:**
```
"[Tool purpose]. Use when [specific conditions]. Do NOT use for [exclusions]. 
Returns: field_name (description), field_name2 (usage guidance). 
Use field_name for [specific purpose]."
```

## JSON Key Naming Rules

JSON field names are the LLM's primary clues for understanding data structure:

- **Descriptive**: `current_time` not `x1`
- **Semantic**: `user_email` not `data_field`  
- **Consistent**: Use same naming pattern across tools
- **Obvious**: Field purpose should be clear from name alone

## Why This Matters

**Poor naming + vague description = Tool failure**
- LLM can't map user intent to tool output
- Results in generic "I got some data but..." responses
- Tool becomes unreliable despite working correctly

**Good naming + clear description = Reliable automation**
- LLM knows exactly when to call tool
- LLM understands how to use each returned field
- Natural, contextual responses to users

## Quick Test
If you removed your tool description and gave the JSON output to a human, could they figure out what each field represents and when to use it? If not, your naming needs work.

The LLM is essentially doing semantic pattern matching - give it clear semantic signals through both descriptive field names and comprehensive usage instructions.