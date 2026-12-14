"""Map observed friction types to practical, non-automated recovery actions."""

RECOVERY_ACTIONS = {
    "Payment failure": (
        "Offer a secure payment retry and clearly show available alternative payment methods."
    ),
    "Cart abandonment": (
        "Show the saved cart and clarify delivery cost, delivery estimate, and return policy before checkout."
    ),
}


def recommend_action(friction_type: str) -> str:
    """Return a reviewed suggested action, never trigger customer outreach."""
    return RECOVERY_ACTIONS.get(
        friction_type,
        "Review the supporting evidence and contact the customer through an approved support workflow."
    )
