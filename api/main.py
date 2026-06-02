import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv("config/.env")

from core.memory import init_db, get_messages, get_trades, log_agent
from core.claude_client import is_mock_mode
from agents.ceo_agent import CEOAgent
from agents.trading_agent import TradingAgent
from agents.risk_agent import RiskAgent
from agents.content_agent import ContentAgent
from agents.dev_agent import DevAgent

# ── init ──
init_db()
ceo     = CEOAgent()
trader  = TradingAgent()
risk    = RiskAgent()
content = ContentAgent()
dev     = DevAgent()

app = FastAPI(title="9CJ Corp API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# ── Pydantic models ──
class ChatRequest(BaseModel):
    message: str

class TradeRequest(BaseModel):
    price: float
    context: str = ""

class RiskRequest(BaseModel):
    balance: float = 10000
    equity: float  = 10000
    open_trades: int = 0

class ContentRequest(BaseModel):
    price: float
    bias: str    = "neutral"
    context: str = ""

class DevRequest(BaseModel):
    error: str  = ""
    code: str   = ""
    goal: str   = ""
    action: str = "debug"   # debug | explain | improve

# ── Routes ──
@app.get("/")
def root():
    return FileResponse("ui/index.html")

@app.get("/health")
def health():
    return {
        "status": "online",
        "app": "9CJ Corp",
        "version": "1.0.0",
        "mock_mode": is_mock_mode(),
        "agents": ["CEO", "ARIA", "REX", "NOVA", "DEV"],
    }

# CHAT (CEO orchestrator)
@app.post("/chat")
def chat(req: ChatRequest):
    reply = ceo.chat(req.message)
    return {"success": True, "data": reply}

# TRADING — ARIA
@app.post("/trade/analyze")
def trade_analyze(req: TradeRequest):
    result = trader.analyze(req.price, req.context)
    return {"success": True, "data": result}

# RISK — REX
@app.post("/risk/check")
def risk_check(req: RiskRequest):
    result = risk.check(req.balance, req.equity, req.open_trades)
    return {"success": True, "data": result}

# CONTENT — NOVA
@app.post("/content/post")
def content_post(req: ContentRequest):
    text = content.write_post(req.price, req.bias, req.context)
    return {"success": True, "data": text}

# DEV — DEV agent
@app.post("/dev/help")
def dev_help(req: DevRequest):
    if req.action == "explain":
        result = dev.explain(req.code)
    elif req.action == "improve":
        result = dev.improve(req.code, req.goal)
    else:
        result = dev.debug(req.error, req.code)
    return {"success": True, "data": result}

# HISTORY & DATA
@app.get("/history")
def history():
    return {"success": True, "data": get_messages(limit=30)}

@app.get("/trades")
def trades():
    return {"success": True, "data": get_trades(limit=20)}

@app.get("/agents/status")
def agents_status():
    return {"success": True, "data": ceo.all_status()}

# static
app.mount("/ui", StaticFiles(directory="ui"), name="ui")
