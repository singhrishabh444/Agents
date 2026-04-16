"""
Agentic AI Starter Project
==========================
A minimal but complete Python agent built with the Anthropic SDK.

Core concepts demonstrated:
  - Tool definition (telling the model what it can do)
  - The agentic loop (model reasons → calls tool → gets result → continues)
  - Multi-turn conversation memory
  - Graceful handling of tool results

Run:
  python agent.py
"""

import anthropic
from tools import TOOL_DEFINITIONS, execute_tool


# ── Configuration ──────────────────────────────────────────────────────────────

MODEL = "claude-opus-4-5"          # swap to claude-haiku-4-5 for faster/cheaper runs
MAX_TOKENS = 4096
SYSTEM_PROMPT = """You are a helpful data assistant with access to tools.
Think step by step. When you need to perform a calculation, run code, or
read/write files — use your tools. Be concise in your final answers."""


# ── The Agent Loop ─────────────────────────────────────────────────────────────

def run_agent(user_message: str, conversation_history: list) -> tuple[str, list]:
    """
    Run one turn of the agent loop.

    The loop works like this:
      1. Send message + history to Claude
      2. Claude either replies with text (done) OR requests a tool call
      3. If tool call → execute it → feed result back → repeat from step 1
      4. Return the final text response

    Args:
        user_message: The user's latest input
        conversation_history: List of previous messages (mutated in place)

    Returns:
        (final_text_response, updated_conversation_history)
    """
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from environment

    # Add the user message to history
    conversation_history.append({"role": "user", "content": user_message})

    print(f"\n{'─'*60}")
    print(f"User: {user_message}")
    print(f"{'─'*60}")

    # ── Agentic loop ──
    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=SYSTEM_PROMPT,
            tools=TOOL_DEFINITIONS,
            messages=conversation_history,
        )

        # Add assistant's response to history
        conversation_history.append({"role": "assistant", "content": response.content})

        # ── Case 1: Model is done — return the text reply ──
        if response.stop_reason == "end_turn":
            final_text = next(
                (block.text for block in response.content if hasattr(block, "text")),
                "(no text response)"
            )
            print(f"\nAssistant: {final_text}")
            return final_text, conversation_history

        # ── Case 2: Model wants to use a tool ──
        if response.stop_reason == "tool_use":
            tool_results = []

            for block in response.content:
                if block.type != "tool_use":
                    continue

                tool_name = block.name
                tool_input = block.input
                tool_use_id = block.id

                print(f"\n  → Tool call: {tool_name}({tool_input})")

                # Execute the tool and capture the result
                result = execute_tool(tool_name, tool_input)

                print(f"  ← Result: {result}")

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use_id,
                    "content": str(result),
                })

            # Feed all tool results back into the conversation
            conversation_history.append({"role": "user", "content": tool_results})
            # Loop continues — Claude will now process the results

        else:
            # Unexpected stop reason — bail out
            print(f"Unexpected stop_reason: {response.stop_reason}")
            break

    return "(agent loop ended unexpectedly)", conversation_history


# ── Interactive Chat ───────────────────────────────────────────────────────────

def chat():
    """Simple interactive REPL for chatting with the agent."""
    conversation_history = []

    print("=" * 60)
    print("  Agentic AI Starter — Anthropic SDK")
    print("  Type 'exit' or 'quit' to stop, 'clear' to reset memory")
    print("=" * 60)
    print("\nTools available:")
    for tool in TOOL_DEFINITIONS:
        print(f"  • {tool['name']}: {tool['description']}")
    print()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("Goodbye!")
            break
        if user_input.lower() == "clear":
            conversation_history = []
            print("Conversation history cleared.\n")
            continue

        _, conversation_history = run_agent(user_input, conversation_history)
        print()


# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    chat()
