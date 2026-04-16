# Agentic AI Starter — Python + Anthropic SDK

A minimal, well-commented agent to learn the core patterns of agentic AI:
tool calling, the ReAct loop, and multi-turn conversation memory.

---

## Setup (5 minutes)

**1. Get an Anthropic API key**
Sign up at https://console.anthropic.com → API Keys → Create Key

**2. Set your API key**
```bash
# Mac / Linux
export ANTHROPIC_API_KEY="sk-ant-..."

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="sk-ant-..."
```

**3. Install the dependency**
```bash
E```

**4. Run the agent**
```bash
python agent.py
```

---

## Try these prompts

Once it's running, test each core capability:

```
# Calculator tool
What is 2 to the power of 32?

# Python execution tool
Write Python code to generate the first 10 Fibonacci numbers

# File tools
Write a haiku about data pipelines to a file called haiku.txt, then read it back

# Multi-step reasoning (uses multiple tools in one turn)
Calculate the mean and standard deviation of [14, 22, 8, 31, 19, 27, 5, 16] using Python

# Memory across turns
My name is Rishabh. (next message) What's my name?
```

---

## Project Structure

```
agentic_ai_starter/
├── agent.py        # The agent loop — READ THIS FIRST
├── tools.py        # Tool definitions and implementations
├── requirements.txt
└── README.md
```

### agent.py — the core loop
This is where all the agentic magic happens. The key function is `run_agent()`:
1. Sends messages to Claude
2. If Claude calls a tool → executes it → feeds result back
3. Loops until Claude gives a final text answer

### tools.py — adding new tools
Each tool needs two things:
- A schema in `TOOL_DEFINITIONS` (what Claude sees)
- A Python function in `execute_tool()` (what actually runs)

---

## How the agentic loop works (diagram)

```
User message
     │
     ▼
┌─────────────┐      stop_reason       ┌──────────────────┐
│   Claude    │ ───── "end_turn" ──────▶│  Return to user  │
│  (LLM API)  │                         └──────────────────┘
└─────────────┘
     │ stop_reason
     │ "tool_use"
     ▼
┌─────────────┐
│ execute_tool│  ← runs your Python function
└─────────────┘
     │ result string
     ▼
Add tool result to conversation history
     │
     └──────────────────────────────────▶ back to Claude ↑
```

---

## What to build next

Once you're comfortable with this starter, here's where to go:

1. **Add a web search tool** — use `requests` + DuckDuckGo or Serper API
2. **Add memory** — save conversation history to a JSON file between sessions
3. **Build a multi-agent system** — one orchestrator agent that delegates to specialist subagents
4. **Add a vector store** — use ChromaDB or Pinecone for long-term memory
5. **Try LangGraph** — for more complex stateful workflows

## Useful resources
- Anthropic docs: https://docs.anthropic.com/en/docs/build-with-claude/tool-use
- Anthropic cookbook: https://github.com/anthropics/anthropic-cookbook
- Claude Agent SDK: https://docs.anthropic.com/en/docs/claude-code/sdk
