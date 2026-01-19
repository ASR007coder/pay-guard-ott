from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt

from app.database import user_engine, payment_engine, UserSessionLocal, PaymentSessionLocal
from app import models, schemas, payments, utils
from app.config import settings

# 1. Initialize Tables
models.Base.metadata.create_all(bind=user_engine)
models.Base.metadata.create_all(bind=payment_engine)

app = FastAPI(title="OTT Multi-DB Secure System")

# 2. CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. OAuth2 Scheme (Looking for 'Authorization: Bearer <token>')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# --- Dependencies ---

def get_user_db():
    db = UserSessionLocal()
    try: yield db
    finally: db.close()

def get_payment_db():
    db = PaymentSessionLocal()
    try: yield db
    finally: db.close()

# JWT Security Guard: Extracts user_id from token
def get_current_user_id(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token payload")
        return int(user_id)
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token expired or invalid")

# --- Routes ---

@app.post("/signup")
def signup(user_in: schemas.UserCreate, db: Session = Depends(get_user_db)):
    if db.query(models.User).filter(models.User.phone == user_in.phone).first():
        raise HTTPException(status_code=400, detail="Phone number already registered")

    base_username = f"@{user_in.last_name.lower()}"
    unique_username = base_username
    counter = 1
    while db.query(models.User).filter(models.User.username == unique_username).first():
        unique_username = f"{base_username}_{counter}"
        counter += 1

    new_user = models.User(
        first_name=user_in.first_name,
        middle_name=user_in.middle_name,
        last_name=user_in.last_name,
        phone=user_in.phone,
        password=utils.hash_password(user_in.password),
        age=user_in.age,
        username=unique_username,
        payment_status=False
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"status": "success", "username": unique_username}

@app.post("/login")
def login(creds: schemas.LoginRequest, db: Session = Depends(get_user_db)):
    # Check Phone or Username
    user = db.query(models.User).filter(
        (models.User.phone == creds.identifier) | (models.User.username == creds.identifier)
    ).first()
    
    if not user or not utils.verify_password(creds.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    # Create Secure Token
    token = utils.create_access_token(data={"sub": str(user.id)})

    return {
        "access_token": token,
        "token_type": "bearer",
        "user_id": user.id,
        "has_paid": user.payment_status
    }# main.py
@app.post("/pay")
def process_payment(
    request: schemas.PaymentRequest, 
    u_db: Session = Depends(get_user_db), 
    p_db: Session = Depends(get_payment_db),
    current_user_id: int = Depends(get_current_user_id)
):
    # 1. Idempotency Check (Keep this, it's good practice!)
    existing_tx = p_db.query(models.Transaction).filter(
        models.Transaction.idempotency_key == request.idempotency_key
    ).first()

    if existing_tx:
        return {
            "status": existing_tx.status,
            "transaction_id": existing_tx.id,
            "is_duplicate": True
        }

    # 2. Create and Force Success (For Development)
    # Ensure this function actually sets tx.status = "SUCCESS"
    tx = payments.initiate_payment(
        p_db, 
        request.amount, 
        current_user_id, 
        request.idempotency_key
    )
    
    # IMPORTANT: You must update the user's "has_paid" status in the USER database
    user = u_db.query(models.User).filter(models.User.id == current_user_id).first()
    if user:
        user.has_paid = True
        u_db.commit()

    # 3. Ensure the return status matches the frontend "SUCCESS"
    return {
        "status": "SUCCESS", # Must be exactly "SUCCESS" for your pay.js
        "transaction_id": tx.id,
        "is_duplicate": False
    }