import json
from agent.llm import call_llm, SYSTEM_PROMPT
from agent.tools import tools_schema
from agent.memory import Memory
from browser.dom import extract_dom

def run_agent(goal, browser):
    memory = Memory(goal)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": goal}
    ]

    while True:
        dom = extract_dom(browser.page, goal)

        messages.append({
            "role": "user",
            "content": f"Relevant elements:\n{json.dumps(dom, ensure_ascii=False)}"
        })

        response = call_llm(messages, tools_schema)
        msg = response.choices[0].message

        if msg.tool_calls:
            call = msg.tool_calls[0]
            name = call.function.name
            args = json.loads(call.function.arguments)

            memory.add(f"{name} {args}")

            if name == "finish":
                print("\n✅ RESULT:\n", args["result"])
                break

            getattr(browser, name)(**args)
        else:
            messages.append(msg)
