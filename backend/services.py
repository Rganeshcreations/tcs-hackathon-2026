from __future__ import annotations

import hashlib
import io
from pathlib import Path
from typing import BinaryIO

import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from backend.models import (
    Customer,
    FrictionFinding,
    JourneyEvent,
    RecoveryRecommendation,
    Session as DatabaseSession,
)
from src.data_pipeline import journey_summary, load_events
from src.friction_engine import detect_frictions


ROOT = Path(__file__).resolve().parent.parent
SAMPLE_PATH = ROOT / "data" / "sample_events.csv"


def analyze_source(source: str | Path | BinaryIO) -> dict:
    events, validation = load_events(source)
    if events.empty:
        return {
            "events": [],
            "validation": validation,
            "summary": [],
            "findings": [],
        }
    findings = detect_frictions(events)
    summary = journey_summary(events).to_dict(orient="records")
    return {
        "events": events.to_dict(orient="records"),
        "validation": validation,
        "summary": summary,
        "findings": findings,
    }


def persist_analysis(db: Session, events: pd.DataFrame, findings: list[dict]) -> int:
    for row in events.itertuples(index=False):
        customer = db.scalar(
            select(Customer).where(Customer.external_id == str(row.customer_id))
        )
        if customer is None:
            customer = Customer(external_id=str(row.customer_id))
            db.add(customer)
            db.flush()

        database_session = db.scalar(
            select(DatabaseSession).where(
                DatabaseSession.external_id == str(row.session_id)
            )
        )
        if database_session is None:
            database_session = DatabaseSession(
                external_id=str(row.session_id),
                customer_id=customer.id,
            )
            db.add(database_session)
            db.flush()

        event_time = row.event_time.to_pydatetime()
        existing_event = db.scalar(
            select(JourneyEvent).where(JourneyEvent.event_id == str(row.event_id))
        )
        if existing_event is None:
            raw_payload = {}
            for key, value in row._asdict().items():
                if pd.isna(value):
                    raw_payload[key] = None
                elif hasattr(value, "isoformat"):
                    raw_payload[key] = value.isoformat()
                else:
                    raw_payload[key] = str(value)
            db.add(JourneyEvent(
                event_id=str(row.event_id),
                session_id=database_session.id,
                event_time=event_time,
                event_type=str(row.event_type),
                product_id=None if pd.isna(row.product_id) else str(row.product_id),
                payment_status=None if pd.isna(row.payment_status) else str(row.payment_status),
                order_status=None if pd.isna(row.order_status) else str(row.order_status),
                feedback_text=None if pd.isna(row.feedback_text) else str(row.feedback_text),
                raw_payload=raw_payload,
            ))
        else:
            existing_event.event_time = event_time
            existing_event.event_type = str(row.event_type)

    db.flush()
    for session_id in events["session_id"].astype(str).unique():
        database_session = db.scalar(
            select(DatabaseSession).where(DatabaseSession.external_id == session_id)
        )
        if database_session is None:
            continue
        session_events = events[events["session_id"].astype(str) == session_id]
        times = pd.to_datetime(session_events["event_time"], utc=True)
        database_session.first_event_at = times.min().to_pydatetime()
        database_session.last_event_at = times.max().to_pydatetime()

    persisted = 0
    for finding in findings:
        database_session = db.scalar(
            select(DatabaseSession).where(
                DatabaseSession.external_id == str(finding["session_id"])
            )
        )
        if database_session is None:
            continue
        signature = hashlib.sha256(
            str(finding["evidence"]).encode("utf-8")
        ).hexdigest()
        existing = db.scalar(
            select(FrictionFinding).where(
                FrictionFinding.session_id == database_session.id,
                FrictionFinding.friction_type == finding["friction_type"],
                FrictionFinding.evidence_signature == signature,
            )
        )
        if existing is not None:
            continue
        record = FrictionFinding(
            session_id=database_session.id,
            friction_type=finding["friction_type"],
            journey_stage=finding["journey_stage"],
            severity=finding["severity"],
            evidence_signature=signature,
            explanation=finding["explanation"],
            confidence_or_limitations=finding["confidence_or_limitations"],
        )
        db.add(record)
        db.flush()
        db.add(RecoveryRecommendation(
            finding_id=record.id,
            action=finding["recommended_action"],
            status="proposed",
        ))
        persisted += 1
    db.commit()
    return persisted
