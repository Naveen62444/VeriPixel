from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json()["status"] == "ok"

def test_image_inspection_is_inconclusive():
    r = client.post("/inspect", files={"file": ("test.png", b"\x89PNG\r\n\x1a\n" + b"sample", "image/png")})
    assert r.status_code == 200
    assert r.json()["assessment"] == "inconclusive"

def test_unsupported_file():
    r = client.post("/inspect", files={"file": ("test.txt", b"hello", "text/plain")})
    assert r.status_code == 415
