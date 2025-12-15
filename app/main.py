from contextlib import asynccontextmanager
from db import create_all_tables


from fastapi import FastAPI
from .routers import customers, transactions, invoices, plans


@asynccontextmanager
async def lifespan(app: FastAPI):
	create_all_tables(app)
	yield


app = FastAPI(lifespan=lifespan)
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)
app.include_router(plans.router)


