import math

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_calculating_circle_area():
    response = client.post("/circle-area", json={"radius": 10})
    assert response.status_code == 200
    data = response.json()
    assert "area" in data
    print("DEBUG:", data)
    assert round(data["area"], 2) == round(math.pi * 100, 2)


def test_calculating_triangle_area():
    response = client.post("/triangle-area", json={"a": 3, "b": 4, "c": 5})
    assert response.status_code == 200
    data = response.json()
    print("DEBUG:", data)
    assert round(data["area"], 2) == 6.0
    assert data["is_right"] is True

# def test_root_message():
#     response = client.get("/")
#     assert response.status_code == 200
#     assert response.json() == {"message": "ok"}