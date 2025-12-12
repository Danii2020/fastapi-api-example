
from typing import Optional
from pydantic import EmailStr
from sqlmodel import Relationship, SQLModel, Field
from .customer_plan import CustomerPlan
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .customers import Customer

class Plan(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(default=None)
    price: int = Field(default=None)
    description: str = Field(default=None)
    customers: list["Customer"] = Relationship(
        back_populates="plans", link_model=CustomerPlan
    )