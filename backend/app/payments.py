import random
from app import models
from app.utils import log_transaction

def initiate_payment(db, amount, user_id, idempotency_key): # Add idempotency_key here
    transaction = models.Transaction(
        amount=amount,
        status="INITIATED",
        user_id=user_id,
        idempotency_key=idempotency_key # Save it to the DB
    )
    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    log_transaction(f"User {user_id} initiated Payment with Key: {idempotency_key}")
    return transaction

def confirm_payment(db, transaction):
    """
    Simulates the bank/gateway response.
    """
    # 70% success rate makes testing smoother than 50/50
    success = random.choices([True, False], weights=[70, 30])[0]
    
    transaction.status = "SUCCESS" if success else "FAILED"
    db.commit()

    log_transaction(f"Payment {transaction.id} result for User {transaction.user_id}: {transaction.status}")
    return transaction