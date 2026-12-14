"""Load, validate, and normalize customer journey event data."""
from __future__ import annotations

from pathlib import Path
from typing import IO

import pandas as pd

REQUIRED_COLUMNS = {"event_id", "customer_id", "session_id", "event_time", "event_type"}
OPTIONAL_COLUMNS = {
    "product_id", "payment_status", "order_status", "feedback_text"
}


def load_events(source: str | Path | IO | pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Return normalized events and a validation report.

    Invalid rows (missing required values or invalid timestamps) are excluded
    and counted in the report. Customer identifiers should be pseudonymous.
    """
    if isinstance(source, pd.DataFrame):
        raw = source.copy()
    else:
        raw = pd.read_csv(source)

    missing = REQUIRED_COLUMNS - set(raw.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    for column in OPTIONAL_COLUMNS:
        if column not in raw.columns:
            raw[column] = pd.NA

    raw = raw[list(REQUIRED_COLUMNS | OPTIONAL_COLUMNS)].copy()
    original_count = len(raw)

    for column in ("event_id", "customer_id", "session_id", "event_type"):
        raw[column] = raw[column].astype("string").str.strip()

    raw["event_time"] = pd.to_datetime(raw["event_time"], errors="coerce", utc=True)
    valid = (
        raw[list(REQUIRED_COLUMNS)].notna().all(axis=1)
        & raw["event_time"].notna()
    )
    for column in ("event_id", "customer_id", "session_id", "event_type"):
        valid &= raw[column].ne("")

    cleaned = raw.loc[valid].copy()
    cleaned["event_type"] = cleaned["event_type"].str.lower().str.strip()
    cleaned["payment_status"] = cleaned["payment_status"].astype("string").str.lower().str.strip()
    cleaned["order_status"] = cleaned["order_status"].astype("string").str.lower().str.strip()
    cleaned = cleaned.sort_values(["session_id", "event_time", "event_id"]).reset_index(drop=True)

    report = {
        "rows_received": original_count,
        "rows_accepted": len(cleaned),
        "rows_rejected": original_count - len(cleaned),
        "sessions": int(cleaned["session_id"].nunique()),
        "customers": int(cleaned["customer_id"].nunique()),
    }
    return cleaned, report


def journey_summary(events: pd.DataFrame) -> pd.DataFrame:
    """Summarize distinct sessions reaching each recognized journey stage."""
    stage_events = {
        "Product viewed": {"product_view", "view_product"},
        "Added to cart": {"add_to_cart", "cart_add"},
        "Checkout started": {"checkout_started", "begin_checkout"},
        "Purchase completed": {"purchase", "order_completed", "purchase_completed"},
    }
    rows = []
    for label, event_names in stage_events.items():
        sessions = events.loc[events["event_type"].isin(event_names), "session_id"].nunique()
        rows.append({"journey_stage": label, "sessions": int(sessions)})
    return pd.DataFrame(rows)
