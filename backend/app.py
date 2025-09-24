from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
from db import get_db, engine
from models import Base
from schemas import EventIn, MetricOut

app = FastAPI(title="QAOps Suite API")

# create tables if not exist (idempotent for dev)
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/events")
def create_event(event: EventIn, db: Session = Depends(get_db)):
    # For demo, we just validate and echo. In real system, persist to events table.
    if len(event.event_id.strip()) == 0:
        raise HTTPException(status_code=400, detail="invalid event_id")
    return {"accepted": True, "event": event.model_dump()}

@app.get("/metrics/defect-leakage", response_model=MetricOut)
def defect_leakage(window_days: int = 90, db: Session = Depends(get_db)):
    sql = text("SELECT value FROM fn_defect_leakage(:w)")
    res = db.execute(sql, {"w": window_days}).fetchone()
    value = float(res[0]) if res else 0.0
    return {"metric": "defect_leakage", "window_days": window_days, "value": value}

@app.get("/metrics/release-stability", response_model=MetricOut)
def release_stability(window_days: int = 90, db: Session = Depends(get_db)):
    sql = text("SELECT value FROM fn_release_stability(:w)")
    res = db.execute(sql, {"w": window_days}).fetchone()
    value = float(res[0]) if res else 0.0
    return {"metric": "release_stability", "window_days": window_days, "value": value}
