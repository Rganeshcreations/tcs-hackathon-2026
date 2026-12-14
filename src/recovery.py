"""Map observed friction types to practical, non-automated recovery actions."""

RECOVERY_ACTIONS = {
    "Payment failure": (
        "Offer a secure payment retry and clearly show available alternative payment methods."
    ),
    "Cart abandonment": (
        "Show the saved cart and clarify delivery cost, delivery estimate, and return policy before checkout."
    ),
    "Delivery delay or uncertainty": (
        "Provide an accurate shipment status, revised estimate, and an approved escalation channel."
    ),
    "Negative feedback or support concern": (
        "Route the concern to the approved support workflow and acknowledge it with a clear next step."
    ),
}


def recommend_action(friction_type: str) -> str:
    """Return a reviewed suggested action, never trigger customer outreach."""
    return RECOVERY_ACTIONS.get(
        friction_type,
        "Review the supporting evidence and contact the customer through an approved support workflow."
    )
