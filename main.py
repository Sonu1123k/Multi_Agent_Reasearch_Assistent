import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from pipeline import generate_draft, generate_critique
import uvicorn

app = FastAPI(title="Multi-Agent AI Research API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define separate payloads for the two stages
class ResearchRequest(BaseModel):
    topic: str

class CritiqueRequest(BaseModel):
    report: str

@app.post("/api/draft")
async def handle_draft(payload: ResearchRequest):
    if not payload.topic.strip():
        raise HTTPException(status_code=400, detail="Topic cannot be empty")
    try:
        return generate_draft(payload.topic)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/critique")
async def handle_critique(payload: CritiqueRequest):
    try:
        critique = generate_critique(payload.report)
        return {"critique": critique}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if os.path.exists("static"):
    app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)