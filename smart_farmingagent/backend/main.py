# backend/main.py
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

# relative import inside package
from .rag_pipeline import RAGAgent

load_dotenv()

BASE_DIR = os.path.dirname(__file__)

app = FastAPI(title="Smart Farming Agent API")
agent = RAGAgent()

# CORS (optional but harmless for dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow from anywhere while developing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (script.js, style.css, etc.) from backend directory under /static
app.mount("/static", StaticFiles(directory=BASE_DIR), name="static")

@app.get("/", response_class=FileResponse)
def serve_home():
    # serve index.html from backend folder
    return FileResponse(os.path.join(BASE_DIR, "index.html"))

class ChatRequest(BaseModel):
    query: str
    region: str = None

@app.post("/chat")
async def chat(req: ChatRequest):
    if not req.query:
        raise HTTPException(status_code=400, detail="query is required")
    try:
        resp = agent.answer(req.query, region=req.region)
        return {"answer": resp}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/recommend_crop")
def recommend_crop(region: str):
    prompt = f"Suggest best crops for this region: {region}"
    return {"recommendation": agent.answer(prompt, region=region)}

@app.get("/mandi_rate")
def mandi_rate(crop: str, region: str = None):
    try:
        price = agent.retriever.get_mandi_rate(crop, region)
        return {"crop": crop, "region": region, "price": price}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/weather")
def weather(region: str):
    try:
        w = agent.retriever.get_weather(region)
        return {"region": region, "weather": w}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
