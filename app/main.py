import time

from contextlib import asynccontextmanager
from db import create_all_tables
from fastapi import FastAPI, Request
from .routers import customers, transactions, invoices, plans

@asynccontextmanager
async def lifespan(app: FastAPI):
	create_all_tables(app)
	yield


app = FastAPI(lifespan=lifespan)

@app.middleware("http")
async def log_request_time(request: Request, call_next) -> Request:
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request: {request.url} completed in: {process_time:.4f} secs.")
    return response

@app.middleware("http")
async def log_request_headers(request: Request, call_next) -> Request:
    print(f"Request: {request.url} header in: {request.headers}")
    response = await call_next(request)
    return response


app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)
app.include_router(plans.router)


