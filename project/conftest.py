import pytest
from api_client import APIClient
from config.config import BASE_URL


@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL)
    yield client
    client.close()
