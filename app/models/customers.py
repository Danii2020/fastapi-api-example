from typing import Optional
from pydantic import EmailStr
from sqlmodel import Relationship, SQLModel, Field
from .customer_plan import CustomerPlan
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .transactions import Transaction
    from .plan import Plan

class CustomerBase(SQLModel):
    name: str = Field(default=None)
    email: EmailStr = Field(default=None)
    age: int = Field(default=None)
    description: Optional[str] = Field(default=None)

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(CustomerBase):
    pass

class Customer(CustomerBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    transactions: list["Transaction"] = Relationship(back_populates="customer")
    plans: list["Plan"] = Relationship(
        back_populates="customers", link_model=CustomerPlan
    )