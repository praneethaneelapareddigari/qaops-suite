from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class TestRun(Base):
    __tablename__ = "test_runs"
    id = Column(Integer, primary_key=True)
    suite = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)  # pass/fail
    total = Column(Integer, default=0)
    passed = Column(Integer, default=0)
    failed = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

class Defect(Base):
    __tablename__ = "defects"
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    severity = Column(String(20), nullable=False)  # low/med/high
    found_phase = Column(String(30), nullable=False)  # pre-release/post-release
    created_at = Column(DateTime, default=datetime.utcnow)

class Deployment(Base):
    __tablename__ = "deployments"
    id = Column(Integer, primary_key=True)
    version = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False)  # success/failed
    incidents = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
