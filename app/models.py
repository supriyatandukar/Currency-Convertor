from sqlalchemy import Column, Integer, Float, String, DateTime
from app.database import Base
from datetime import datetime

class Conversion(Base):
    __tablename__ = "conversions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    from_currency = Column(String)
    to_currency = Column(String)
    exchange_rate = Column(Float)
    converted_amount = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)