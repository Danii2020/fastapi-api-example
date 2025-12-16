from sqlmodel import Session
from db import engine
from app.models import Customer, Transaction

session = Session(engine)
customer = Customer(
    name="Daniel",
    description="Profe Platzi",
    age=26,
    email="daniel2@example.com"
)

session.add(customer)
session.commit()

for x in range(100):
    session.add(
        Transaction(
            customer_id=customer.id or 1,
            description=f"Test transaction {x + 1}",
            amount=10 * x + 1
        )
    )
session.commit()