from pydantic import BaseModel
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .customers import Customer
    from .transactions import Transaction

class Invoice(BaseModel):
    id: int
    customer: "Customer"
    transactions: list["Transaction"]
    total: int

    @property
    def total_amount(self):
        return sum(transaction.amount for transaction in self.transactions)