"""Transparent customer-journey friction rules with supporting evidence."""
from __future__ import annotations

import pandas as pd

from src.recovery import recommend_action

PURCHASE_EVENTS = {"purchase", "order_completed", "purchase_completed"}
NEGATIVE_FEEDBACK_TERMS = (
    "bad", "broken", "cancelled", "complaint", "declined",
    "delay", "delayed", "difficult", "disappointed", "failed",
    "issue", "late", "poor", "problem", "refund", "returned",
)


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
        reported_payment_event_ids = set()
        for _, event in failed.iterrows():
            event_id = str(event["event_id"])
            if event_id in reported_payment_event_ids:
                continue
            reported_payment_event_ids.add(event_id)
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

        delivery = group[
            group["event_type"].isin({
                "delivery_delayed", "delivery_delay", "shipment_delayed"
            })
            | group["order_status"].isin({
                "delayed", "delay", "late", "uncertain"
            }).fillna(False)
        ]
        reported_delivery_event_ids = set()
        for _, event in delivery.iterrows():
            event_id = str(event["event_id"])
            if event_id in reported_delivery_event_ids:
                continue
            reported_delivery_event_ids.add(event_id)
            findings.append({
                "friction_type": "Delivery delay or uncertainty",
                "customer_id": customer_id,
                "session_id": str(session_id),
                "journey_stage": "Post-purchase / Delivery",
                "severity": "Medium",
                "evidence": (
                    f"Event {event_id}: event_type={event['event_type']}; "
                    f"order_status={event['order_status']}"
                ),
                "explanation": (
                    "The recorded delivery or order status indicates delay or uncertainty."
                ),
                "confidence_or_limitations": (
                    "Observed status signal only; actual root cause and customer impact are unknown."
                ),
                "recommended_action": recommend_action("Delivery delay or uncertainty"),
            })

        negative_feedback = group[
            group["event_type"].isin({
                "negative_feedback", "support_complaint", "support_ticket"
            })
            | group["feedback_text"].fillna("").str.lower().apply(
                lambda text: any(term in text for term in NEGATIVE_FEEDBACK_TERMS)
            )
        ]
        reported_feedback_event_ids = set()
        for _, event in negative_feedback.iterrows():
            event_id = str(event["event_id"])
            if event_id in reported_feedback_event_ids:
                continue
            reported_feedback_event_ids.add(event_id)
            findings.append({
                "friction_type": "Negative feedback or support concern",
                "customer_id": customer_id,
                "session_id": str(session_id),
                "journey_stage": "Post-purchase / Support",
                "severity": "Medium",
                "evidence": (
                    f"Event {event_id}: event_type={event['event_type']}; "
                    f"feedback_text={event['feedback_text']}"
                ),
                "explanation": (
                    "The recorded feedback or support event contains a negative concern signal."
                ),
                "confidence_or_limitations": (
                    "Text signal only; this does not prove a cause of abandonment."
                ),
                "recommended_action": recommend_action(
                    "Negative feedback or support concern"
                ),
            })
    return findings
