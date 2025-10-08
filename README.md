# langgraph-task-prioritization-agent
LangGraph Agent that prioritizes tasks

## Input

```json
{
  "action": "prioritize",
  "tasks": [
    {
      "id": 1,
      "name": "Task 1",
      "size": "100",
      "deadline": "2025-10-08"
    },
    {
      "id": 2,
      "name": "Task 2",
      "size": "120",
      "deadline": "2025-10-09"
    }
  ]
}
```

envVars: <br>
      - key: API_TOKEN <br>
      - value: changeme123

## Run

buildCommand: "pip install -r requirements.txt" <br>
startCommand: "uvicorn app:app --host 0.0.0.0 --port 10000"