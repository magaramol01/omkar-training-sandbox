from fastapi.testclient import TestClient
from fastpractice import app

client = TestClient(app)

def test_vessel_crud_lifecycle():
    assert client.get("/health").status_code == 200

    payload = {
        "name": "MV Coral Star",
        "imo": 9123456,
        "type": "Container",
        "flag": "SG",
        "gross_tonnage": 42000,
    }
    created = client.post("/vessels", json=payload)
    assert created.status_code == 201
    assert client.post("/vessels", json=payload).status_code == 409

    patched = client.patch("/vessels/9123456", json={"flag": "PA"})
    assert patched.status_code == 200
    assert patched.json()["flag"] == "PA"

    assert client.delete("/vessels/9123456").status_code == 204
    assert client.get("/vessels/9123456").status_code == 404