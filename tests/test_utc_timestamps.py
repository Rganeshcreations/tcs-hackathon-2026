from datetime import datetime, timezone

from backend.models import (
    Customer,
    FrictionFinding,
    JourneyEvent,
    RecoveryRecommendation,
    Session,
    utc_now,
)


def test_utc_now_returns_naive_utc_for_mysql_datetime():
    before = datetime.now(timezone.utc).replace(tzinfo=None)
    timestamp = utc_now()
    after = datetime.now(timezone.utc).replace(tzinfo=None)

    assert timestamp.tzinfo is None
    assert before <= timestamp <= after


def test_all_model_timestamp_defaults_use_utc_clock():
    models = (Customer, Session, JourneyEvent, FrictionFinding, RecoveryRecommendation)
    for model in models:
        value = model.__table__.c.created_at.default.arg(None)
        assert value.tzinfo is None

    for default in (
        RecoveryRecommendation.__table__.c.updated_at.default,
        RecoveryRecommendation.__table__.c.updated_at.onupdate,
    ):
        value = default.arg(None)
        assert value.tzinfo is None
