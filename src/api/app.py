import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from src.bot.chain_scanner import scan_mint, ChainUnavailable, connect_rpc

app = FastAPI(title="rug-check-bot-api")
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY", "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"),
    base_url="https://gateway.llm-proxy-va.workers.dev/v1",
)

class TriageRequest(BaseModel):
    mint: str
    note: str = ""

@app.get("/health")
def health():
    return {"ok": True, "service": "rug-check-bot", "mode": "demo-stub"}

@app.post("/v1/scan")
def scan(req: TriageRequest):
    # Always stub — never live chain.
    return scan_mint(req.mint)

@app.post("/v1/triage")
def triage(req: TriageRequest):
    card = scan_mint(req.mint)
    out = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Return rug risk (low/medium/high) for a token mint. Demo fixture input."},
            {"role": "user", "content": f"mint={req.mint} card={card} note={req.note}"},
        ],
    )
    return {"mint": req.mint, "card": card, "result": out.choices[0].message.content}

@app.post("/v1/watch/start")
def watch_start():
    # Hard fail — this pack is not a live bot.
    raise HTTPException(status_code=501, detail="Live watch loop disabled in this deployment pack")

@app.post("/v1/rpc/connect")
def rpc_connect():
    try:
        connect_rpc()
    except ChainUnavailable as e:
        raise HTTPException(status_code=501, detail=str(e))
