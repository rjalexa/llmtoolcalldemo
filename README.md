# LLM Tool Calling Demo via OpenRouter

This is an enhanced demonstration of how Large Language Models (LLMs) can call external tools/functions through the OpenRouter API broker. The demo showcases the fundamental two-step process that enables LLMs to interact with real-world data and systems, now with multiple tool selection capabilities.

## What This Demo Shows

When you ask questions like "What time is it?" or "What's 15 * 23?", the LLM goes through a sophisticated process:

1. **Intent Analysis**: The LLM analyzes your question to understand what you're asking for
2. **Tool Selection**: Based on your query, it decides which available tools can fulfill your request
3. **Tool Execution**: The selected tool is executed to gather the requested information
4. **Response Generation**: The LLM crafts a natural, conversational response using the tool's output

This demonstrates how LLMs can move beyond generating text to actually interacting with systems and providing real-time information. The enhanced version shows how LLMs can choose between multiple tools based on the specific needs of each query.
## Process Workflow

```mermaid
graph TD
    A[User Query] --> B{LLM Processing}
    B --> C[Intent Analysis]
    C --> D[Tool Selection]
    D --> E[Tool Execution]
    E --> F[Response Generation]
    F --> G[Final Response to User]
    
    subgraph "Step 1: Intent Analysis & Tool Selection"
        C --> D
    end
    
    subgraph "Step 2: Response Generation"
        E --> F
    end
    
    style B fill:#f9f,stroke:#333
    style C fill:#bbf,stroke:#333
    style D fill:#bbf,stroke:#333
    style E fill:#bfb,stroke:#333
    style F fill:#bfb,stroke:#333
```

## Why Two API Calls Are Needed

The two API calls represent a fundamental separation of responsibilities in LLM tool calling:

### Call 1 - Intent Analysis & Tool Selection:

The LLM reads your user message ("What time is it?" or "What's 15 * 23?")
- It analyzes the semantic meaning and intent
- It compares this against your tool descriptions to find matches
- It decides which tool(s) to use based on the query:
  - For time queries: "This user wants current time info, and I have a get_current_time tool"
  - For math queries: "This user wants to calculate something, and I have a calculate_math tool"
- It returns a tool call request (not a final answer)

### Call 2 - Response Generation:

After you execute the actual function and return results
- The LLM takes those concrete results and crafts a natural, conversational response
- It synthesizes the raw data into human-friendly text

### The Cognitive Process analogy:

Think of it like asking a human assistant who has access to various tools:
- Understanding: "The user wants to know the time" or "The user needs a calculation"
- Tool Selection: "I need to check my clock" vs. "I need to use a calculator"
- Tool Execution: [You run the actual function]
- Response Crafting: "It's currently 2:30 PM" vs. "The result is 345"

## Getting Started

### Prerequisites

- Python 3.8+
- [uv](https://docs.astral.sh/uv/) for dependency management
- An OpenRouter API key

### Setup

1. Export your OpenRouter API key to an environment variable:
   ```bash
   export OPENROUTER_API_KEY=your_api_key_here
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

3. Run the demo:
   ```bash
   python main.py
   ```

## Crafting Effective Tool Descriptions and Response Structures

### Tool Description Essentials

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

### Multiple Tool Selection

With multiple tools, descriptions become even more critical:

- Each tool must have **distinct, non-overlapping purposes**
- Usage conditions should be **specific and mutually exclusive** when possible
- The LLM uses these descriptions to decide which tool to call

### JSON Key Naming Rules

JSON field names are the LLM's primary clues for understanding data structure:

- **Descriptive**: `current_time` not `x1`
- **Semantic**: `user_email` not `data_field`
- **Consistent**: Use same naming pattern across tools
- **Obvious**: Field purpose should be clear from name alone

### Why This Matters

**Poor naming + vague description = Tool failure**
- LLM can't map user intent to tool output
- Results in generic "I got some data but..." responses
- Tool becomes unreliable despite working correctly

**Good naming + clear description = Reliable automation**
- LLM knows exactly when to call each tool
- LLM understands how to use each returned field
- Natural, contextual responses to users

### Quick Test

If you removed your tool description and gave the JSON output to a human, could they figure out what each field represents and when to use it? If not, your naming needs work.

The LLM is essentially doing semantic pattern matching - give it clear semantic signals through both descriptive field names and comprehensive usage instructions.

## Learn More

This demo illustrates the core concepts of LLM tool calling. In production applications, you would expand this pattern to include:
- Multiple tools with various capabilities (like our time and calculator tools)
- Error handling for tool execution
- More sophisticated intent analysis
- Complex workflows combining multiple tools
- Rate limiting and usage tracking
- Caching for frequently requested data

## Tool Selection Examples

The enhanced demo shows how LLMs choose between different tools:

1. **Time Tool Selection**: "What time is it?", "Is it afternoon yet?", "What day is it today?"
2. **Calculator Tool Selection**: "What's 124 * 56?", "Calculate 25% of 800", "Divide 1024 by 16"
3. **No Tool Needed**: "Tell me about Python programming", "Explain the theory of relativity"
4. **Complex Decision Making**: "What time will it be in 3 hours?" (might use both tools)
5. **Multiple Tool Usage**: "It's 3:00 PM now. What time will it be when 150 minutes have passed, and what is 150 divided by 60?" (should use both tools)

Each tool has distinct, clearly defined purposes that help the LLM make the right choice.