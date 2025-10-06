from langgraph.graph import StateGraph, END

# Our agent's state schema
class TaskState(dict):
    tasks: list
    prioritized: list

# Function that prioritizes tasks
def prioritize_tasks(state: TaskState) -> TaskState:
    tasks = state.get("tasks", [])
    if not tasks:
        return {"tasks": [], "prioritized": []}

    # Dummy logic: shorter tasks get higher priority
    scored = sorted(tasks, key=lambda t: len(t))
    return {"tasks": tasks, "prioritized": scored}

# Build LangGraph workflow
def build_graph():
    graph = StateGraph(TaskState)
    graph.add_node("prioritize", prioritize_tasks)
    graph.set_entry_point("prioritize")
    graph.set_finish_point("prioritize")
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
