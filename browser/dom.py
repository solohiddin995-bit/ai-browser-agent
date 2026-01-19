def extract_dom(page, goal):
    elements = page.evaluate("""
    () => Array.from(document.querySelectorAll("a, button, input"))
      .map((el, i) => ({
        tag: el.tagName.toLowerCase(),
        text: el.innerText || "",
        placeholder: el.placeholder || "",
        selector: el.tagName.toLowerCase() + `:nth-of-type(${i+1})`
      }))
    """)

    goal_words = goal.lower().split()
    scored = []

    for el in elements:
        score = sum(w in (el["text"] + el["placeholder"]).lower() for w in goal_words)
        el["score"] = score
        scored.append(el)

    return sorted(scored, key=lambda x: x["score"], reverse=True)[:15]

