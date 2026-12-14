import uuid

from sqlalchemy import text

from backend.database import SessionLocal, engine
from backend.models import Customer


def test_mysql_connection_and_safe_customer_crud():
    with engine.connect() as connection:
        assert connection.execute(text("SELECT 1")).scalar() == 1

    external_id = f"pytest-{uuid.uuid4()}"
    db = SessionLocal()
    try:
        customer = Customer(external_id=external_id)
        db.add(customer)
        db.commit()
        db.refresh(customer)
        customer_id = customer.id

        found = db.query(Customer).filter(Customer.id == customer_id).first()
        assert found is not None

        found.external_id = f"{external_id}-updated"
        db.commit()
        db.refresh(found)
        assert found.external_id.endswith("-updated")

        db.delete(found)
        db.commit()
        assert db.query(Customer).filter(Customer.id == customer_id).first() is None
    finally:
        db.close()


def test_required_tables_exist():
    expected = {
        "customers",
        "sessions",
        "journey_events",
        "friction_findings",
        "recovery_recommendations",
    }
    with engine.connect() as connection:
        tables = {
            row[0]
            for row in connection.execute(text("SHOW TABLES")).fetchall()
        }
    assert expected.issubset(tables)
