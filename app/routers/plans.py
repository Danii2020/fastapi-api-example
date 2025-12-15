from fastapi import APIRouter
from ..models import Plan
from db import SessionDep
from sqlmodel import select

router = APIRouter(tags=["plans"])

@router.post("/plans", response_model=Plan)
def create_plan(plan_data: Plan, session: SessionDep):
    plan = Plan.model_validate(plan_data.model_dump())
    session.add(plan)
    session.commit()
    session.refresh(plan)
    return plan

@router.get("/plans", response_model=list[Plan])
def list_plans(sesssion: SessionDep):
    return sesssion.exec(select(Plan)).all()