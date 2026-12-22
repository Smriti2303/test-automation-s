"""In-process API assertions; no separately running server required."""
import pytest
from fastapi.testclient import TestClient
from apiserver import app

client = TestClient(app)

@pytest.mark.parametrize("path,expected", [
    ("/add/2/2", 4), ("/subtract/2/2", 0), ("/multiply/2/2", 4),
    ("/add/-1/1", 0), ("/multiply/0/5", 0),
])
def test_api(path, expected):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json()["result"] == expected

def test_invalid_parameter():
    assert client.get("/add/a/2").status_code == 422
