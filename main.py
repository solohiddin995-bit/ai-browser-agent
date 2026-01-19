from browser.driver import Browser
from agent.planner import run_agent

goal = input("🧠 Введите задачу: ")

browser = Browser()
run_agent(goal, browser)
