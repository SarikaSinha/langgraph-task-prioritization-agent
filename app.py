from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
import os
from my_agent import run_agent

app = FastAPI(title="LangGraph Task Prioritization Agent API")

# Load API token from environment variable
API_TOKEN = os.getenv("API_TOKEN", "changeme123")  # Set this in Render

class AgentInput(BaseModel):
    input: dict

@app.post("/run_agent")
async def run_agent_endpoint(data: AgentInput, request: Request):
    # Validate token
    auth_header = request.headers.get("Authorization")
    if not auth_header or auth_header != f"Bearer {API_TOKEN}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    result = run_agent(data.input)
    return {"output": result}

@app.get("/")
def root():
    return {"message": "LangGraph Task Prioritization Agent is running!"}

# -----------------------------
# DEBUG ROUTE TO CATCH ALL REQUESTS
# -----------------------------
@app.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def catch_all(full_path: str, request: Request):
    """
    Debug route to see EXACTLY what Watsonx Orchestrate is sending.
    This will log method, path, headers, and body.
    """
    body = await request.body()
    return {
        "method": request.method,
        "path": full_path,
        "headers": dict(request.headers),
        "body": body.decode()
    }
