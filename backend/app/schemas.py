from pydantic import BaseModel, Field
from typing import Optional

# --- USER SCHEMAS ---

class UserCreate(BaseModel):
    """Schema for Registering a New User"""
    first_name: str
    last_name: str
    middle_name: Optional[str] = None
    phone: str
    age: int
    password: str = Field(..., min_length=8, max_length=72)

class LoginRequest(BaseModel):
    """Schema for Login (Handles Phone or @username)"""
    identifier: str
    password: str

class LoginResponse(BaseModel):
    """Response sent back after successful login"""
    user_id: int
    username: str
    full_name: str
    has_paid: bool

# --- PAYMENT SCHEMAS ---

class PaymentRequest(BaseModel):
    """Request to initiate a payment"""
    amount: float
    user_id: int  # Essential to link who is paying
    idempotency_key: str

class PaymentResponse(BaseModel):
    """Response returned to the frontend after simulation"""
    transaction_id: int
    status: str

    class Config:
        # This allows the API to return SQLAlchemy models directly
        from_attributes = True