# tests/conftest.py
#This gives every test a ready-to-use API client.
import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    return TestClient(app)
