"""Transparent customer-journey friction rules with supporting evidence."""
from __future__ import annotations

import pandas as pd

from src.recovery import recommend_action

PURCHASE_EVENTS = {"purchase", "order_completed", "purchase_completed"}


def detect_frictions(events: pd.DataFrame) -> list[dict]:
    """Detect observed payment failures and session-level cart abandonment signals.

    A cart abandonment signal means a cart-add event exists without a recorded
    purchase-completion event in that same session. It is not proof of intent
    or of the reason the customer left.
    """
    findings: list[dict] = []
    for session_id, group in events.groupby("session_id", sort=True):
        group = group.sort_values("event_time")
        customer_id = str(group["customer_id"].iloc[0])
        failed = group[
            group["event_type"].isin({"payment_failed", "payment_failure"})
            | group["payment_status"].eq("failed").fillna(False)
        ]
        for _, event in failed.iterrows():
            findings.append({
                "friction_type": "Payment failure",
                "customer_id": customer_id,
                "session_id": str(session_id),
                "journey_stage": "Payment",
                "severity": "High",
                "evidence": (
                    f"Event {event['event_id']}: event_type={event['event_type']}; "
                    f"payment_status={event['payment_status']}"
                ),
                "explanation": "A failed payment signal is explicitly present in this session.",
                "confidence_or_limitations": "Observed event signal; the underlying payment cause is not available.",
                "recommended_action": recommend_action("Payment failure"),
            })

        has_cart = group["event_type"].isin({"add_to_cart", "cart_add"}).any()
        has_purchase = group["event_type"].isin(PURCHASE_EVENTS).any()
        if has_cart and not has_purchase:
            cart_event = group[group["event_type"].isin({"add_to_cart", "cart_add"})].iloc[-1]
            findings.append({
                "friction_type": "Cart abandonment",
                "customer_id": customer_id,
                "session_id": str(session_id),
                "journey_stage": "Cart / Checkout",
                "severity": "Medium",
                "evidence": (
                    f"Session contains cart event {cart_event['event_id']} "
                    "and no purchase-completion event."
                ),
                "explanation": (
                    "The recorded session added an item to the cart but contains no "
                    "purchase-completion event."
                ),
                "confidence_or_limitations": (
                    "Session-level abandonment signal only; the customer may have purchased "
                    "later or in another session."
                ),
                "recommended_action": recommend_action("Cart abandonment"),
            })
    return findings
