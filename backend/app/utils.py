import jwt
import logging
from datetime import datetime, timedelta
from passlib.context import CryptContext
from app.config import settings

# 1. Setup Password Hashing (bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    """Turns plain text into a secure hash, capped at 72 chars for bcrypt."""
    return pwd_context.hash(password[:72])

def verify_password(plain_password, hashed_password):
    """Compares login password with the hashed version in DB."""
    return pwd_context.verify(plain_password[:72], hashed_password)


# 2. JWT (JSON Web Token) Logic
def create_access_token(data: dict):
    """Creates a signed JWT token using the secret key from .env"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


# 3. Logging Logic
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    handlers=[
        logging.FileHandler("transactions.log"),
        logging.StreamHandler()
    ]
)

def log_transaction(message: str):
    """Logs payment events to the console and file."""
    logging.info(message)