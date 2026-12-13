import uuid
import httpx

BASE_URL = "http://api:8000"


def test_health():
    response = httpx.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_ambulance():
    label = f"AMB-TEST-{uuid.uuid4().hex[:8]}"

    response = httpx.post(
        f"{BASE_URL}/ambulances",
        json={"label": label, "status": "available"},
    )

    assert response.status_code == 201
    assert response.json()["label"] == label


def test_list_ambulances():
    response = httpx.get(f"{BASE_URL}/ambulances")
    assert response.status_code == 200
    assert isinstance(response.json(), list)