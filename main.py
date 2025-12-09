from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title='Strategy Agent')

# Simple local fallback for strategy simulation
def simulate_strategy(snapshot: dict, forecast: dict = None, params: dict = None) -> dict:
    score = 0
    if snapshot:
        # crude heuristic: more keys -> higher score
        score = len(snapshot)
    return {"plan": "hold", "score": score}

class StrategyRequest(BaseModel):
    snapshot: dict
    forecast: dict = None
    params: dict = None

@app.post("/simulate")
def simulate(req: StrategyRequest):
    result = simulate_strategy(req.snapshot, req.forecast, req.params)
    return {"strategy": result}
