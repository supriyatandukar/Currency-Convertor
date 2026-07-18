from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas import CurrencyRequest
from app.services import convert_currency
from app.database import get_db
from app.models import Conversion

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Welcome to the Currency Converter!"}

@router.get("/about")
def about():
    return {
        "project": "Currency Converter",
        "developer": "Your Name",
        "framework": "FastAPI"
    }

@router.post("/convert")
def convert_currency_route(request: CurrencyRequest, db: Session = Depends(get_db)):
    try:
        result = convert_currency(request.amount, request.from_currency, request.to_currency)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    conversion = Conversion(
        amount=result["amount"],
        from_currency=result["from_currency"],
        to_currency=result["to_currency"],
        exchange_rate=result["exchange_rate"],
        converted_amount=result["converted_amount"]
    )

    db.add(conversion)
    db.commit()
    db.refresh(conversion)

    return result

@router.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(Conversion).order_by(Conversion.id.desc()).all()

@router.get("/history/{conversion_id}")
def get_conversion(conversion_id: int, db: Session = Depends(get_db)):
    conversion = db.query(Conversion).filter(Conversion.id == conversion_id).first()
    if not conversion:
        raise HTTPException(status_code=404, detail="Conversion not found")
    return conversion

@router.delete("/history/{conversion_id}")
def delete_conversion(conversion_id: int, db: Session = Depends(get_db)):
    conversion = db.query(Conversion).filter(Conversion.id == conversion_id).first()
    if not conversion:
        raise HTTPException(status_code=404, detail="Conversion not found")

    db.delete(conversion)
    db.commit()
    return {"message": "Conversion deleted successfully"}