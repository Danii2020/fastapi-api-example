from typing import Optional
from pydantic import BaseModel, EmailStr
from sqlmodel import SQLModel

class CustomerBase(SQLModel):
    name: str
    email: EmailStr
    age: int
    description: Optional[str] = None

class CustomerRequest(CustomerBase):
    pass

class Customer(CustomerBase, table=True):
    id: Optional[int] = None

class Transaction(BaseModel):
    id: int
    amount: int
    description: str

class Invoice(BaseModel):
    id: int
    customer: Customer
    transactions: list[Transaction]
    total: int

    @property
    def total_amount(self):
        return sum(transaction.amount for transaction in self.transactions)