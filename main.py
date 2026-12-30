# API layer: entry point
import logging
import uuid

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

from app import repository, service
from app.logger import request_id_var, setup_logging

setup_logging()
repository.init_db()
log = logging.getLogger("shop.api")
app = FastAPI()


class OrderIn(BaseModel):
    email: str
    quantity: int = Field(gt=0, le=100)


@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = uuid.uuid4().hex[:8]
    request_id_var.set(request_id)
    log.info("request started %s %s", request.method, request.url.path)
    try:
        response = await call_next(request)
    except Exception:
        log.exception("request failed")
        raise
    log.info("request finished status=%s", response.status_code)
    response.headers["X-Request-ID"] = request_id
    return response


@app.post("/orders", status_code=201)
def create_order(order: OrderIn):
    log.info("route create_order quantity=%s", order.quantity)  # no email
    return service.create_order(order.email, order.quantity)


@app.get("/orders/{order_id}")
def read_order(order_id: int):
    order = repository.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order