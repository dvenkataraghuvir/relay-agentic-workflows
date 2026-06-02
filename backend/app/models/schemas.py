from pydantic import BaseModel

class RunRequest(BaseModel):
    input: str
    context: dict = {}

class RunResponse(BaseModel):
    run_id: str
    status: str
