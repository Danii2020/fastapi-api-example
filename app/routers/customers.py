from ..models import Customer, CustomerCreate, CustomerUpdate, PlanStatus, CustomerPlan, Plan
from db import SessionDep
from sqlmodel import select
from fastapi import HTTPException, Query, status, APIRouter
from sqlalchemy.exc import IntegrityError

router = APIRouter(tags=["customers"])


@router.post(
    "/customers",
    response_model=Customer,
    status_code=status.HTTP_201_CREATED
)
async def create_customer(customer_data: CustomerCreate, session: SessionDep):
    customer = Customer.model_validate(customer_data.model_dump())
    try:
        session.add(customer)
        session.commit()
        session.refresh(customer)
        return customer
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )




@router.get("/customers", response_model=list[Customer])
async def list_customers(session: SessionDep):
    return session.exec(select(Customer)).all()


@router.get("/customers/{customer_id}")
async def read_customer(customer_id: int, session: SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
    return customer


@router.delete("/customers/{customer_id}")
async def delete_customer(customer_id: int, session: SessionDep):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
    session.delete(customer)
    session.commit()
    return {"detail": "ok"}


@router.patch(
    "/customers/{customer_id}",
    response_model=Customer,
    status_code=status.HTTP_201_CREATED,
)
async def update_customer(
    customer_id: int, customer_data: CustomerUpdate, session: SessionDep
):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
    customer_data_dict = customer_data.model_dump(exclude_unset=True)
    customer.sqlmodel_update(customer_data_dict)
    session.add(customer)
    session.commit()
    session.refresh(customer)
    return customer

@router.post("/customers/{customer_id}/plans/{plan_id}")
async def subscribe_customer_to_plan(customer_id: int, plan_id: int,
                                     session: SessionDep, plan_status: PlanStatus = Query()):
    customer = session.get(Customer, customer_id)
    plan = session.get(Plan, plan_id)

    if not customer or not plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer or plan not found"
        )

    customer_plan = CustomerPlan(
        plan_id=plan.id,
        customer_id=customer.id,
        status=plan_status
    ) # type: ignore
    session.add(customer_plan)
    session.commit()
    session.refresh(customer_plan)
    return customer_plan

@router.get("/customers/{customer_id}/plans")
async def list_customer_plans(customer_id: int, session: SessionDep,
                              plan_status: PlanStatus = Query()):
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found"
        )
    stmt = ( # statement
        select(CustomerPlan)
        .where(
            CustomerPlan.customer_id == customer.id,
            CustomerPlan.status == plan_status
        )
    )
    plans = session.exec(stmt).all()
    return plans

@router.patch("/customers/{customer_id}/plans/{plan_id}",
              response_model=CustomerPlan,
              status_code=status.HTTP_201_CREATED)
async def update_customer_plan(customer_id: int, plan_id: int,
                               session: SessionDep, status_value: PlanStatus
):
    stmt = select(CustomerPlan).where(
        CustomerPlan.customer_id == customer_id,
        CustomerPlan.plan_id == plan_id
    )
    customer_plan_db = session.exec(stmt).first()
    if not customer_plan_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Customer or plan not found"
        )
    customer_plan_db.sqlmodel_update({"status": status_value})
    session.add(customer_plan_db)
    session.commit()
    session.refresh(customer_plan_db)
    return customer_plan_db