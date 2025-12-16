from pydantic import BaseModel
from sqlmodel import select
from db import SessionDep
from ..models import Customer, Transaction, TransactionCreate
from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import func
from math import ceil

router = APIRouter(tags=["transactions"])

class TransactionsPage(BaseModel):
    transactions: list[Transaction]        # o List[Transaction] si Transaction es compatible con Pydantic/SQLModel
    total: int
    total_pages: int
    items_in_page: int
    current_page: int
    skip: int
    limit: int

@router.post("/transactions", status_code=status.HTTP_201_CREATED)
async def create_transaction(transaction_data: TransactionCreate, session: SessionDep):
    transaction = transaction_data.model_dump()
    customer = session.get(Customer, transaction.get("customer_id"))
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
    )
    transaction_db = Transaction.model_validate(transaction)
    session.add(transaction_db)
    session.commit()
    session.refresh(transaction_db)
    return transaction_db

@router.get("/transactions", response_model=TransactionsPage)
async def list_transactions(session: SessionDep,
                            skip: int = Query(0, ge=0, description="Registers to skip."),
                            limit: int = Query(10, ge=1, description="Number of registers.")):
    total = session.exec(select(func.count()).select_from(Transaction)).first() or 0
    if total == 0:
        return {
            "transactions": [],
            "total": 0,
            "total_pages": 0,
            "items_in_page": 0,
            "current_page": 0,
            "skip": skip,
            "limit": limit
        }
    if skip >= total:
        max_valid_skip = max(0, (ceil(total / limit) -1) * limit)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"Value skip={skip} is out of range: there are only {total} transactions"
                f"Use skip from 0 to {max_valid_skip} or adjust limit."
            )
        )
    query = select(Transaction).offset(skip).limit(limit)
    transactions = session.exec(query).all()

    total_pages = ceil(total / limit)
    current_page = (skip // limit) + 1
    items_in_page = len(transactions)

    return {
        "transactions": transactions,
        "total": total,
        "total_pages": total_pages,
        "items_in_page": items_in_page,
        "current_page": current_page,
        "skip": skip,
        "limit": limit,
    }