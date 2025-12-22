import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool
from sqlmodel import SQLModel, Session, create_engine
from dotenv import load_dotenv
from app.main import app

import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_TEST_URL", "")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session
    app.dependency_overrides["get_session"] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
