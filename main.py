

from fastapi import FastAPI
from starlette.testclient import TestClient

app = FastAPI()

@app.get("/health")
async def health():
    return {"status": "Healthy"}


client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status" : "Healthy"}