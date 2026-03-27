from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from policy_engine import PolicyEngine

app = FastAPI()
engine = PolicyEngine("policy.yaml")

class ValidationRequest(BaseModel):
    content: str
    payload_type: str
    session_id: str

@app.post("/validate")
def validate(request: ValidationRequest):
    result = engine.check(request.content)
    if result["decision"] == "block":
        raise HTTPException(status_code=400, detail=result)
    return result

@app.get("/health")
def health():
    return {"status": "ok"}
