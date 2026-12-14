from __future__ import annotations

from contextlib import asynccontextmanager
from io import BytesIO

import pandas as pd
from fastapi import Depends, FastAPI, File, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from backend.database import Base, engine, get_db
from backend.models import (
    Customer, FrictionFinding, JourneyEvent, RecoveryRecommendation,
    Session as DatabaseSession,
)
from backend.services import SAMPLE_PATH, analyze_source, persist_analysis

@asynccontextmanager
async def lifespan(app: FastAPI):
    import backend.models  # noqa: F401
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="TATA Aura Operations API", version="2.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5173", "http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Content-Type"],
)

ALLOWED_CASE_STATUSES = {"proposed", "in_progress", "resolved", "dismissed"}


class CaseStatusUpdate(BaseModel):
    status: str = Field(min_length=1, max_length=32)


@app.get("/")
def root() -> dict:
    return {"service": "TATA Aura Operations API", "docs": "/docs", "health": "/health"}


@app.get("/health")
def health() -> dict:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail="MySQL is unavailable") from exc


def _run_analysis(source, label: str, db: Session) -> dict:
    try:
        result = analyze_source(source)
        if result["events"]:
            events = pd.DataFrame(result["events"])
            events["event_time"] = pd.to_datetime(events["event_time"], utc=True)
            result["persisted_findings"] = persist_analysis(db, events, result["findings"])
        else:
            result["persisted_findings"] = 0
        return {"source": label, **result}
    except ValueError as exc:
        db.rollback()
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:
        db.rollback()
        raise HTTPException(status_code=500, detail="Analysis could not be stored. Check server logs.") from exc


@app.get("/analyze/sample")
def preview_sample(db: Session = Depends(get_db)) -> dict:
    """Backward-compatible preview endpoint used by the original API smoke test."""
    return analyze_source(SAMPLE_PATH) | {"source": "Synthetic sample dataset"}


@app.post("/analyze/sample")
def analyze_sample(db: Session = Depends(get_db)) -> dict:
    return _run_analysis(SAMPLE_PATH, "Synthetic sample dataset", db)


@app.post("/analyze/upload")
async def analyze_upload(file: UploadFile = File(...), db: Session = Depends(get_db)) -> dict:
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Upload a CSV file.")
    content = await file.read(10 * 1024 * 1024 + 1)
    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="CSV file must be 10 MB or smaller.")
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded CSV is empty.")
    return _run_analysis(BytesIO(content), "Uploaded dataset", db)


@app.get("/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db)) -> dict:
    sessions = db.query(func.count(DatabaseSession.id)).scalar() or 0
    customers = db.query(func.count(Customer.id)).scalar() or 0
    events = db.query(func.count(JourneyEvent.id)).scalar() or 0
    open_cases = (
        db.query(func.count(RecoveryRecommendation.id))
        .filter(RecoveryRecommendation.status.in_(["proposed", "in_progress"]))
        .scalar() or 0
    )
    resolved_cases = (
        db.query(func.count(RecoveryRecommendation.id))
        .filter(RecoveryRecommendation.status == "resolved")
        .scalar() or 0
    )
    purchases = (
        db.query(func.count(JourneyEvent.id))
        .filter(JourneyEvent.event_type.in_(["purchase", "order_completed", "purchase_completed"]))
        .scalar() or 0
    )
    cart_sessions = (
        db.query(func.count(func.distinct(DatabaseSession.id)))
        .join(JourneyEvent)
        .filter(JourneyEvent.event_type.in_(["add_to_cart", "cart_add"]))
        .scalar() or 0
    )
    purchase_sessions = (
        db.query(func.count(func.distinct(DatabaseSession.id)))
        .join(JourneyEvent)
        .filter(JourneyEvent.event_type.in_(["purchase", "order_completed", "purchase_completed"]))
        .scalar() or 0
    )
    completion = round((purchase_sessions / cart_sessions) * 100, 1) if cart_sessions else 0
    stage_events = {
        "Product views": ["product_view", "view_product"],
        "Added to cart": ["add_to_cart", "cart_add"],
        "Checkout started": ["checkout_started", "begin_checkout"],
        "Orders placed": ["purchase", "order_completed", "purchase_completed"],
    }
    journey = []
    for label, names in stage_events.items():
        count = (
            db.query(func.count(func.distinct(JourneyEvent.session_id)))
            .filter(JourneyEvent.event_type.in_(names)).scalar() or 0
        )
        journey.append({"stage": label, "sessions": count})
    return {
        "sessions": sessions, "customers": customers, "events": events,
        "orders": purchases, "open_cases": open_cases,
        "resolved_cases": resolved_cases, "checkout_completion": completion,
        "journey": journey, "data_available": events > 0,
    }


@app.get("/findings")
def list_findings(
    status: str | None = None,
    priority: str | None = None,
    search: str | None = None,
    limit: int = Query(default=100, ge=1, le=250),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> dict:
    query = (
        db.query(FrictionFinding, DatabaseSession, Customer, RecoveryRecommendation)
        .join(DatabaseSession, FrictionFinding.session_id == DatabaseSession.id)
        .join(Customer, DatabaseSession.customer_id == Customer.id)
        .outerjoin(RecoveryRecommendation, RecoveryRecommendation.finding_id == FrictionFinding.id)
    )
    if status:
        query = query.filter(RecoveryRecommendation.status == status)
    if priority:
        query = query.filter(FrictionFinding.severity == priority)
    if search:
        term = f"%{search.strip()}%"
        query = query.filter(
            (Customer.external_id.ilike(term))
            | (FrictionFinding.friction_type.ilike(term))
            | (FrictionFinding.journey_stage.ilike(term))
            | (DatabaseSession.external_id.ilike(term))
        )
    total = query.count()
    rows = query.order_by(FrictionFinding.created_at.desc()).offset(offset).limit(min(limit, 250)).all()
    findings = []
    for finding, session, customer, recommendation in rows:
        findings.append({
            "id": finding.id,
            "case_id": f"CASE-{finding.id:05d}",
            "customer_id": customer.external_id,
            "session_id": session.external_id,
            "issue": finding.friction_type,
            "stage": finding.journey_stage,
            "priority": finding.severity,
            "explanation": finding.explanation,
            "evidence": finding.confidence_or_limitations,
            "status": recommendation.status if recommendation else "proposed",
            "recommended_action": recommendation.action if recommendation else "",
            "created_at": finding.created_at.isoformat() if finding.created_at else None,
        })
    return {"findings": findings, "total": total, "limit": min(limit, 250), "offset": offset}


@app.patch("/findings/{finding_id}/status")
def update_finding_status(
    finding_id: int,
    update: CaseStatusUpdate,
    db: Session = Depends(get_db),
) -> dict:
    if update.status not in ALLOWED_CASE_STATUSES:
        raise HTTPException(status_code=422, detail=f"Status must be one of: {', '.join(sorted(ALLOWED_CASE_STATUSES))}")
    recommendation = db.query(RecoveryRecommendation).filter(
        RecoveryRecommendation.finding_id == finding_id
    ).order_by(RecoveryRecommendation.id.desc()).first()
    if recommendation is None:
        raise HTTPException(status_code=404, detail="Finding or recovery recommendation not found")
    recommendation.status = update.status
    db.commit()
    db.refresh(recommendation)
    return {"finding_id": finding_id, "status": recommendation.status, "updated_at": recommendation.updated_at.isoformat() if recommendation.updated_at else None}


@app.get("/customers")
def list_customers(
    search: str | None = None,
    limit: int = Query(default=100, ge=1, le=250),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
) -> dict:
    query = db.query(Customer)
    if search:
        query = query.filter(Customer.external_id.ilike(f"%{search.strip()}%"))
    total = query.count()
    rows = query.order_by(Customer.id.desc()).offset(offset).limit(min(limit, 250)).all()
    return {"customers": [
        {
            "id": item.id,
            "external_id": item.external_id,
            "sessions": len(item.sessions),
            "created_at": item.created_at.isoformat() if item.created_at else None,
        } for item in rows
    ], "total": total}


@app.get("/journeys/summary")
def journeys_summary(db: Session = Depends(get_db)) -> dict:
    data = dashboard_summary(db)
    return {"journey": data["journey"], "sessions": data["sessions"]}


@app.get("/operations/orders")
def list_orders(db: Session = Depends(get_db)) -> dict:
    purchase_types = ["purchase", "order_completed", "purchase_completed"]
    rows = (
        db.query(JourneyEvent, DatabaseSession, Customer)
        .join(DatabaseSession, JourneyEvent.session_id == DatabaseSession.id)
        .join(Customer, DatabaseSession.customer_id == Customer.id)
        .filter(JourneyEvent.event_type.in_(purchase_types))
        .order_by(JourneyEvent.event_time.desc()).limit(250).all()
    )
    return {"orders": [
        {"event_id": event.event_id, "session_id": session.external_id,
         "customer_id": customer.external_id, "event_time": event.event_time.isoformat(),
         "status": event.order_status or "recorded"}
        for event, session, customer in rows
    ], "total": len(rows)}


@app.get("/operations/payments")
def list_payments(db: Session = Depends(get_db)) -> dict:
    rows = (
        db.query(JourneyEvent, DatabaseSession, Customer)
        .join(DatabaseSession, JourneyEvent.session_id == DatabaseSession.id)
        .join(Customer, DatabaseSession.customer_id == Customer.id)
        .filter(
            (JourneyEvent.event_type.in_(["payment_failed", "payment_failure"]))
            | (JourneyEvent.payment_status.isnot(None))
        )
        .order_by(JourneyEvent.event_time.desc()).limit(250).all()
    )
    return {"payments": [
        {"event_id": event.event_id, "session_id": session.external_id,
         "customer_id": customer.external_id, "event_time": event.event_time.isoformat(),
         "event_type": event.event_type, "status": event.payment_status or event.event_type}
        for event, session, customer in rows
    ], "total": len(rows)}
