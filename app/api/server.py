from fastapi import FastAPI
from app.api.websocket import router as ws_router
from app.api.metrics import record

app = FastAPI()
app.include_router(ws_router)

@app.middleware("http")
async def add_latency(request, call_next):
    import time
    start = time.time()
    response = await call_next(request)
    record(start)
    return response

@app.get("/health")
def health():
    return {"status": "ok"}
