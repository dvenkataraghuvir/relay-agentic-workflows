from fastapi import APIRouter, WebSocket

router = APIRouter()

@router.post("/runs")
async def start_run(payload: dict):
    # TODO: start LangGraph workflow
    return {"run_id": "demo-run-001", "status": "started"}

@router.post("/runs/{run_id}/resume")
async def resume_run(run_id: str, approved: bool = True):
    # TODO: resume LangGraph from Redis checkpoint
    return {"run_id": run_id, "status": "resumed", "approved": approved}

@router.websocket("/ws/runs/{run_id}")
async def run_websocket(websocket: WebSocket, run_id: str):
    await websocket.accept()
    # TODO: stream LangGraph step events
    await websocket.send_json({"type": "connected", "run_id": run_id})
    await websocket.close()
