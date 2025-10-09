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

## Running agent locally

buildCommand: "pip install -r requirements.txt" <br>
startCommand: "uvicorn app:app --host 0.0.0.0 --port 10000"

## Adding the agent to watsonx orchestrate instance

<p>
Add agents from third-party platforms as a collaborator agent:

From Provider, select External agent.

In the Authentication type, select Bearer token.

In the Service instance URL, enter the URL to connect to the server where the external AI agent is hosted.

In the Display name, enter the display name of the agent.

In the Description of agent capabilities, enter a description of what it can do to help your users. The description must contain the most used keywords that enable the system to determine the better agent that helps the users. For guidance on writing descriptions, see the Recommendations for agent descriptions section.

Click Import agent.
</p>