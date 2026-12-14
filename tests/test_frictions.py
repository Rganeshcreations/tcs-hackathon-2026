import pandas as pd

from src.data_pipeline import load_events
from src.friction_engine import detect_frictions


def test_detects_payment_failure_and_cart_abandonment_with_evidence():
    raw = pd.DataFrame([
        {"event_id":"1","customer_id":"C1","session_id":"S1","event_time":"2026-01-01T10:00:00Z","event_type":"add_to_cart"},
        {"event_id":"2","customer_id":"C1","session_id":"S1","event_time":"2026-01-01T10:01:00Z","event_type":"payment_failed","payment_status":"failed"},
        {"event_id":"3","customer_id":"C2","session_id":"S2","event_time":"2026-01-01T10:00:00Z","event_type":"add_to_cart"},
        {"event_id":"4","customer_id":"C3","session_id":"S3","event_time":"2026-01-01T10:00:00Z","event_type":"add_to_cart"},
        {"event_id":"5","customer_id":"C3","session_id":"S3","event_time":"2026-01-01T10:02:00Z","event_type":"purchase"},
    ])
    events, _ = load_events(raw)
    findings = detect_frictions(events)
    kinds = [item["friction_type"] for item in findings]
    assert kinds.count("Payment failure") == 1
    assert kinds.count("Cart abandonment") == 2
    assert all(item["evidence"] for item in findings)
    assert all(item["recommended_action"] for item in findings)


def test_payment_status_failure_is_detected_without_event_name():
    raw = pd.DataFrame([
        {"event_id":"1","customer_id":"C1","session_id":"S1","event_time":"2026-01-01T10:00:00Z","event_type":"payment_attempt","payment_status":"failed"},
    ])
    events, _ = load_events(raw)
    findings = detect_frictions(events)
    assert findings[0]["friction_type"] == "Payment failure"
