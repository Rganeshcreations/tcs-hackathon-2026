from io import BytesIO

from fastapi import Depends, FastAPI, HTTPException, UploadFile
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

from backend.database import Base, engine, get_db
from backend.models import Customer
from backend.services import SAMPLE_PATH, analyze_source, persist_analysis

app = FastAPI(title="Customer Journey Friction Backend")


class CustomerUpdate(BaseModel):
    external_id: str


@app.on_event("startup")
def startup() -> None:
    import backend.models  # noqa: F401

    Base.metadata.create_all(engine)


@app.get("/health")
def health() -> dict:
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "database": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail="MySQL is unavailable") from exc


@app.get("/analyze/sample")
def analyze_sample(db: Session = Depends(get_db)) -> dict:
    try:
        result = analyze_source(SAMPLE_PATH)
        import pandas as pd

        if result["events"]:
            events = pd.DataFrame(result["events"])
            events["event_time"] = pd.to_datetime(events["event_time"], utc=True)
            persist_analysis(db, events, result["findings"])
        return {"source": "Synthetic sample dataset", **result}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/analyze/upload")
async def analyze_upload(
    file: UploadFile,
    db: Session = Depends(get_db),
) -> dict:
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Upload a CSV file.")
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="The uploaded CSV is empty.")
    try:
        result = analyze_source(BytesIO(content))
        import pandas as pd

        if result["events"]:
            events = pd.DataFrame(result["events"])
            events["event_time"] = pd.to_datetime(events["event_time"], utc=True)
            persist_analysis(db, events, result["findings"])
        return {"source": "Uploaded dataset", **result}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/customers")
def list_customers(db: Session = Depends(get_db)) -> dict:
    customers = db.query(Customer).order_by(Customer.id).all()
    return {
        "customers": [
            {"id": item.id, "external_id": item.external_id}
            for item in customers
        ]
    }


@app.patch("/customers/{external_id}")
def update_customer(
    external_id: str,
    update: CustomerUpdate,
    db: Session = Depends(get_db),
) -> dict:
    customer = db.query(Customer).filter(Customer.external_id == external_id).first()
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    existing = db.query(Customer).filter(Customer.external_id == update.external_id).first()
    if existing is not None and existing.id != customer.id:
        raise HTTPException(status_code=409, detail="Customer external_id already exists")
    customer.external_id = update.external_id
    db.commit()
    db.refresh(customer)
    return {"id": customer.id, "external_id": customer.external_id}


@app.delete("/customers/{external_id}")
def delete_customer(external_id: str, db: Session = Depends(get_db)) -> dict:
    customer = db.query(Customer).filter(Customer.external_id == external_id).first()
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    db.delete(customer)
    db.commit()
    return {"deleted": True, "external_id": external_id}
