from ..models import Invoice
from fastapi import APIRouter

router = APIRouter(tags=["invoices"])

@router.post("/invoices")
async def create_invoice(invoice_data: Invoice):
    return invoice_data