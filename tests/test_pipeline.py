import pandas as pd
import pytest

from src.data_pipeline import load_events, journey_summary


def sample():
    return pd.DataFrame([
        {"event_id":"1","customer_id":"C1","session_id":"S1","event_time":"2026-01-01T10:00:00Z","event_type":"product_view"},
        {"event_id":"2","customer_id":"C1","session_id":"S1","event_time":"bad-time","event_type":"add_to_cart"},
    ])


def test_load_events_rejects_bad_timestamp_and_adds_optional_columns():
    events, report = load_events(sample())
    assert len(events) == 1
    assert report["rows_received"] == 2
    assert report["rows_rejected"] == 1
    assert "payment_status" in events.columns


def test_load_events_requires_core_schema():
    with pytest.raises(ValueError, match="Missing required columns"):
        load_events(pd.DataFrame({"event_id": ["1"]}))


def test_journey_summary_counts_distinct_sessions():
    events, _ = load_events(sample().iloc[[0]])
    summary = journey_summary(events)
    assert summary.loc[summary["journey_stage"] == "Product viewed", "sessions"].iloc[0] == 1
