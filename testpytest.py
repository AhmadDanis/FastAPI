from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

#Test home api
def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message":"Hello world"}
