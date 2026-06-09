import pytest
import requests
from restful_b.constants import BASE_URL, HEADERS

@pytest.fixture
def auth_session():
    session = requests.Session()
    session.headers.update(HEADERS)

    auth_data = {
        "username": "admin",
        "password": "password123"
    }
    response = requests.post(f"{BASE_URL}/auth", json=auth_data)
    token = response.json()["token"]

    session.headers["Cookie"] = f"token={token}"

    yield session

