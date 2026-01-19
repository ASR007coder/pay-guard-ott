from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Define URLs for two separate databases
USER_DB_URL = "sqlite:///./users.db"
PAYMENT_DB_URL = "sqlite:///./payments.db"

# Create two separate engines
user_engine = create_engine(USER_DB_URL, connect_args={"check_same_thread": False})
payment_engine = create_engine(PAYMENT_DB_URL, connect_args={"check_same_thread": False})

# Create separate session factories
UserSessionLocal = sessionmaker(bind=user_engine, autoflush=False, autocommit=False)
PaymentSessionLocal = sessionmaker(bind=payment_engine, autoflush=False, autocommit=False)

Base = declarative_base()