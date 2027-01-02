import os
import secrets
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import APIKeyHeader

from database.db import add_order, get_orders, init_db
from schemas import OrderData

load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY or not API_KEY.strip():
    raise ValueError("API_KEY is not found in .env!")
API_KEY = API_KEY.strip()

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def verify_api_key(x_api_key: str | None = Depends(api_key_header)):
    if not x_api_key or not secrets.compare_digest(
        x_api_key.encode("utf-8"), API_KEY.encode("utf-8")
    ):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")
        
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="AI Order & CRM API", lifespan=lifespan)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "AI Order & CRM API"}


@app.get("/orders", dependencies=[Depends(verify_api_key)])
def list_orders():
    orders = get_orders()
    return {"count": len(orders), "orders": orders}

@app.post("/webhook/order", status_code=201, dependencies=[Depends(verify_api_key)])
def receive_order_webhook(order: OrderData):
    order_id = add_order(**order.model_dump())
    return {
        "status": "saved",
        "order_id": order_id,
        "order": order.model_dump(),
    }
