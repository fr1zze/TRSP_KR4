
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create():
    r = client.post("/products", json={"name":"Test","description":"Desc"})
    assert r.status_code == 200

def test_not_found():
    r = client.get("/products/999")
    assert r.status_code == 404
