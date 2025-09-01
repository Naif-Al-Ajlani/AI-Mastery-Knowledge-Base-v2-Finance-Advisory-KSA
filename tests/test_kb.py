from fastapi.testclient import TestClient
from src.app.main import create_app

client = TestClient(create_app())
KEY = {"x-api-key": "devkey123"}

def test_health():
    assert client.get("/health").status_code == 200

def test_import_and_query():
    payload = {
      "resources":[
        {
          "category":"KSA Ecosystem","subcategory":"Open Banking",
          "resource":"SAMA Open Banking Policy (v1)","type":"PDF",
          "url":"https://example.com/policy.pdf","why":"Foundation for AIS/PIS.",
          "skills":["Open Banking"],"projects":["eligibility engine"],"events":["Sandbox"],
          "recall_tags":["sama"]
        }
      ]
    }
    r = client.post("/kb/import", json=payload, headers=KEY)
    assert r.status_code == 200
    q = client.get("/kb/resources", params={"skill":"Open Banking"}, headers=KEY)
    assert q.status_code == 200
    assert len(q.json()) >= 1
