from langgraph.graph import StateGraph, END
from langchain_ollama import OllamaLLM
import os

# Our agent's state schema
class TaskState(dict):
    tasks: list
    prioritized: list
 #   prioritization_method: str

llm = OllamaLLM(
            model=os.getenv("MODEL", "granite4:tiny-h"),
        )

prompt_template = """
You are a task prioritization agent. Given a task with the following attributes:
- size: {size}
- deadline: {deadline}
- impact: {impact}

Prioritize this task relative to others based on:
- Smaller size = higher priority
- Earlier deadline = higher priority
- Higher impact = higher priority

Return a priority score or label (e.g., High, Medium, Low) with a brief explanation.
"""
# Function that prioritizes tasks
def prioritize_tasks(state: TaskState):
    #prioritization_method = state.get("prioritization_method", "size")  # default to size
    tasks = state.get("tasks", [])

    if not tasks:
        return {"tasks": [], "prioritized": []}

    # Make LLM call to prioritize tasks based on metadata
    priorities = []
    
    for task in tasks:
        prompt = prompt_template.format(
            size=task["size"],
            deadline=task["deadline"],
            impact=task["impact"]
        )
        priority = llm.invoke(prompt)
        priorities.append((task, priority))

    # Sort tasks by priority and return prioritized list
    sorted_tasks = sorted(priorities, key=lambda x: x[1], reverse=True)
    return {"tasks": [t[0] for t in sorted_tasks], "prioritized": [t[1] for t in sorted_tasks]}

# Add a node for Human in loop to ask user for the prioritization method - size ,deadline
def get_prioritization_method(state: TaskState):
    print("Please select a prioritization method:")
    print("1. By size")
    print("2. By deadline")
    choice = input("Enter your choice (1/2): ")
    
    if choice == "1":
        state["prioritization_method"] = "size"
    elif choice == "2":
         state["prioritization_method"] = "deadline"

# Build LangGraph workflow
def build_graph():
    graph = StateGraph(TaskState)
   #graph.add_node("get_prioritization_method", get_prioritization_method)
    graph.add_node("prioritize_tasks", prioritize_tasks)
    graph.set_entry_point("prioritize_tasks")
    graph.set_finish_point("prioritize_tasks")
    return graph.compile()

# Expose a simple runner
def run_agent(input_data: dict) -> dict:
    action = input_data.get("action")

    if action == "prioritize":
        tasks = input_data.get("tasks", [])
        workflow = build_graph()
        result = workflow.invoke({"tasks": tasks})
        return {"tasks": result.get("tasks"), "prioritized": result.get("prioritized")}
    else:
        return {"error": "Unknown action. Try 'prioritize'."}
