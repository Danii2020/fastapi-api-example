from sqlmodel import SQLModel, Field
from enum import Enum

class PlanStatus(str, Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    CANCELED = "canceled"

class CustomerPlan(SQLModel, table=True):
    id: int = Field(primary_key=True)
    plan_id: int = Field(foreign_key="plan.id")
    customer_id: int = Field(foreign_key="customer.id")
    status: PlanStatus = Field(default=PlanStatus.ACTIVE)
