from pydantic import EmailStr, field_validator
from sqlmodel import Relationship, SQLModel, Field, Session, select
from .customer_plan import CustomerPlan
from typing import TYPE_CHECKING, Optional
from db import engine

if TYPE_CHECKING:
    from .transactions import Transaction
    from .plan import Plan

class CustomerBase(SQLModel):
    name: str = Field(default=None, min_length=2)
    email: EmailStr = Field(default=None, unique=True)
    age: int = Field(default=None, min_length=5)
    description: Optional[str] = Field(default=None)

    # @field_validator("email")
    # @classmethod
    # def validate_email(cls, value):
    #     session = Session(engine)
    #     query = select(Customer).where(Customer.email == value)
    #     result = session.exec(query).first()
    #     if result:
    #         raise ValueError("This email is already registered.")
    #     return value

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        return value.strip()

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