# langgraph-task-prioritization-agent
LangGraph Agent that prioritizes tasks

## Input
### Task details
attributes: <br>
    - id : identifier<br>
    - name: Name<br>
    - size: number to depict the size (bigger number indicating larger)<br>
    - deadline: due date<br>
    - impact: number to depict the impact (bigger number indicating higher priority )

```json
{
  "action": "prioritize",
  "tasks": [
    {
      "id": 1,
      "name": "Task 1",
      "size": "100",
      "deadline": "2025-10-08",
      "impact": "3"
    },
    {
      "id": 2,
      "name": "Task 2",
      "size": "120",
      "deadline": "2025-10-09",
      "impact": "1"
    }
  ]
}
```

envVars: <br>
      - key: API_TOKEN <br>
      - value: changeme123

## Ollama setup
 - Download ollama
 - pull model (llama3:latest or granite4:latest)

## Running agent locally

buildCommand: "pip install -r requirements.txt" <br>
startCommand: "uvicorn app:app --host 0.0.0.0 --port 10000"

## Adding the agent to watsonx orchestrate instance
### watsonx orchestrate
https://www.ibm.com/products/watsonx-orchestrate

<p>
Add agents from third-party platforms as a collaborator agent:

From Provider, select External agent.

In the Authentication type, select Bearer token.

In the Service instance URL, enter the URL to connect to the server where the external AI agent is hosted.

In the Display name, enter the display name of the agent.

In the Description of agent capabilities, enter a description of what it can do to help your users. The description must contain the most used keywords that enable the system to determine the better agent that helps the users. For guidance on writing descriptions, see the Recommendations for agent descriptions section.

Click Import agent.
</p>

## Sample curl command
curl -X POST \
  http://localhost:10000/run_agent \
  -H 'Authorization: Bearer changeme123' \
  -H 'Content-Type: application/json' \
  -d '{"input": {"action": "prioritize", "tasks": [{"name": "Task1", "size": 10, "deadline": 5, "impact": 5}, {"name": "Task2", "size": 20, "deadline": 3, "impact": 1}]}}';