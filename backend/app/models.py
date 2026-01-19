from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    first_name = Column(String)
    middle_name = Column(String, nullable=True)
    last_name = Column(String)
    phone = Column(String, unique=True)
    password = Column(String) # Remember to hash this!
    age = Column(Integer)
    
    # New Fields requested
    payment_status = Column(Boolean, default=False)
    payment_duration = Column(String, nullable=True) # e.g., "1 Month", "6 Months"

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    status = Column(String) # SUCCESS, FAILED
    user_id = Column(Integer)
    idempotency_key = Column(String, unique=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)