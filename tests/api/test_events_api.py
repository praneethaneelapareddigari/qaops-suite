import json, pathlib
import jsonschema
import requests

SCHEMA = json.load(open(pathlib.Path(__file__).parent / "schemas" / "event_schema.json"))

def validate_event(evt):
    jsonschema.validate(instance=evt, schema=SCHEMA)

def test_events_roundtrip(base_url):
    evt = {
        "event_id": "evt-123",
        "source": "pytest",
        "status": "ok",
        "payload": {"k": "v", "n": 1}
    }
    validate_event(evt)
    r = requests.post(f"{base_url}/events", json=evt, timeout=5)
    assert r.status_code == 200
    body = r.json()
    assert body.get("accepted") is True
    validate_event(body["event"])
