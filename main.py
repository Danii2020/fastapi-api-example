from db import SessionDep
from models.models import Customer


from fastapi import FastAPI, HTTPException
from datetime import datetime
from models import CustomerRequest, Transaction, Invoice, Customer, CustomerBase

import zoneinfo


app = FastAPI()

country_timezones = {
    "CO": "America/Bogota",
    "ECU": "America/Guayaquil",
    "MX": "America/Mexico_City"
}

db_customers: list[Customer] = []

@app.get('/')
async def root():
    return {"message": "Hello, world!"}

@app.get("/current-time/{iso_code}/{hour_format}")
async def get_current_time(iso_code: str, hour_format:int):
    timezone_str = country_timezones.get(iso_code.upper(), "ECU")
    tz = zoneinfo.ZoneInfo(timezone_str)
    result_format = "I" if hour_format == 12 else "H"
    now = datetime.now(tz).strftime(f"%Y-%m-%d %{result_format}:%M:%S")
    return {
        "current_time": now
    }

@app.post("/customers", response_model=Customer)
async def create_customer(customer_data: CustomerRequest, session: SessionDep):
    customer = Customer.model_validate(customer_data.model_dump())
    customer.id = len(db_customers)
    db_customers.append(customer)
    return customer

@app.get("/customers", response_model=list[Customer])
async def list_customers():
    return db_customers

@app.get("/customer/{customer_id}")
async def get_customer(customer_id:int):
    customer = next((c for c in db_customers if c.id == customer_id), None)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@app.post("/transactions")
async def create_transaction(transaction_data: Transaction):
    return transaction_data

@app.post("/invoices")
async def create_invoice(invoice_data: Invoice):
    return invoice_data