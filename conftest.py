from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import pytest

from main import app, Base, get_db

TEST_DATABASE_URL = (
    "postgresql+psycopg://user:password@localhost:5433/ecommerce_test"
)

engine_test = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine_test
)


@pytest.fixture
def client():

    Base.metadata.create_all(bind=engine_test)

    def override_get_db():
        db = TestingSessionLocal()

        try:
            yield db

        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client

    Base.metadata.drop_all(bind=engine_test)

    app.dependency_overrides.clear()


@pytest.fixture
def produto_existente(client):

    response = client.post(
        "/produtos",
        json={
            "nome": "Mouse",
            "preco": 100.0,
            "estoque": 10,
            "ativo": True
        }
    )

    return response.json()