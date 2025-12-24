import time
import os

from contextlib import asynccontextmanager
from typing import Annotated
from db import create_all_tables
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from .routers import customers, transactions, invoices, plans
from dotenv import load_dotenv

load_dotenv()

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


security = HTTPBasic()

@app.get("/")
async def root(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    if credentials.username == "daniel" and credentials.password == os.environ.get("PASSWORD", ""):
        return {"message": f"Hey, {credentials.username}!"}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED
    )

app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)
app.include_router(plans.router)


