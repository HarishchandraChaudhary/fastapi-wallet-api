from fastapi import FastAPI, HTTPException
from typing import List
from datetime import datetime
from models import (
    User, 
    Transaction, 
    WalletUpdateRequest, 
    UserResponse, 
    WalletUpdateResponse
)

# Initialize FastAPI app
app = FastAPI(
    title="Wallet Management API",
    description="A simple wallet management system with user and transaction APIs",
    version="1.0.0"
)

# In-memory data stores (replace with actual database in production)
users_db = {
    1: User(id=1, name="Alice Johnson", email="alice@example.com", phone="1234567890", wallet_balance=100.0),
    2: User(id=2, name="Bob Smith", email="bob@example.com", phone="0987654321", wallet_balance=50.0),
    3: User(id=3, name="Carol Davis", email="carol@example.com", phone="5551234567", wallet_balance=75.0),
}

transactions_db = [
    Transaction(
        id=1, 
        user_id=1, 
        amount=100.0, 
        type="credit", 
        timestamp=datetime.now(),
        description="Initial wallet balance"
    ),
    Transaction(
        id=2, 
        user_id=2, 
        amount=50.0, 
        type="credit", 
        timestamp=datetime.now(),
        description="Initial wallet balance"
    ),
    Transaction(
        id=3, 
        user_id=3, 
        amount=75.0, 
        type="credit", 
        timestamp=datetime.now(),
        description="Initial wallet balance"
    ),
]

transaction_counter = 4

# API Endpoints

@app.get("/", tags=["Root"])
def read_root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Wallet Management API",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/users", response_model=List[UserResponse], tags=["Users"])
def list_users():
    """
    List Users API - Fetch all users details (name, email, phone) along with their wallet balance
    """
    return [
        UserResponse(
            id=user.id,
            name=user.name,
            email=user.email,
            phone=user.phone,
            wallet_balance=user.wallet_balance
        )
        for user in users_db.values()
    ]

@app.put("/users/{user_id}/wallet", response_model=WalletUpdateResponse, tags=["Wallet"])
def update_wallet(user_id: int, wallet_update: WalletUpdateRequest):
    """
    Update Wallet API - Add or update an amount in any particular user's wallet
    
    - **user_id**: The ID of the user whose wallet to update
    - **amount**: The amount to add (positive) or subtract (negative) from wallet
    - **description**: Optional description for the transaction
    """
    global transaction_counter
    
    # Check if user exists
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user = users_db[user_id]
    amount = wallet_update.amount
    
    # Check if user has sufficient balance for debit transactions
    if amount < 0 and user.wallet_balance + amount < 0:
        raise HTTPException(
            status_code=400, 
            detail="Insufficient wallet balance for this transaction"
        )
    
    # Update wallet balance
    user.wallet_balance += amount
    
    # Create transaction record
    transaction_type = "credit" if amount >= 0 else "debit"
    new_transaction = Transaction(
        id=transaction_counter,
        user_id=user_id,
        amount=amount,
        type=transaction_type,
        timestamp=datetime.now(),
        description=wallet_update.description or f"Wallet {transaction_type}"
    )
    
    transactions_db.append(new_transaction)
    transaction_counter += 1
    
    return WalletUpdateResponse(
        message=f"Wallet updated successfully. {transaction_type.title()} of ${abs(amount):.2f}",
        wallet_balance=user.wallet_balance,
        transaction_id=new_transaction.id
    )

@app.get("/users/{user_id}/transactions", response_model=List[Transaction], tags=["Transactions"])
def fetch_transactions(user_id: int):
    """
    Fetch Transactions API - Fetch all wallet transactions for a specific user by passing their user_id
    
    - **user_id**: The ID of the user whose transactions to fetch
    """
    # Check if user exists
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Filter transactions for the specific user
    user_transactions = [
        transaction for transaction in transactions_db 
        if transaction.user_id == user_id
    ]
    
    # Sort by timestamp (newest first)
    user_transactions.sort(key=lambda x: x.timestamp, reverse=True)
    
    return user_transactions

@app.get("/users/{user_id}", response_model=UserResponse, tags=["Users"])
def get_user(user_id: int):
    """
    Get a specific user by ID
    """
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    user = users_db[user_id]
    return UserResponse(
        id=user.id,
        name=user.name,
        email=user.email,
        phone=user.phone,
        wallet_balance=user.wallet_balance
    )

# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
