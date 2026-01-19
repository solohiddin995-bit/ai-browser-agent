from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = """
You are an autonomous browser agent.

Rules:
- You do not know the website
- You reason step by step
- You choose elements by meaning, not selectors
- Use ReAct: Thought -> Action
"""

def call_llm(messages, tools):
    return client.chat.completions.create(
        model="gpt-4.1",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )
