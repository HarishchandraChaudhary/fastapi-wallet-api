from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class User(BaseModel):
    id: int
    name: str
    email: str  # Regular string instead of EmailStr
    phone: str
    wallet_balance: float = 0.0


class Transaction(BaseModel):
    id: int
    user_id: int
    amount: float
    type: str  # 'credit' or 'debit'
    timestamp: datetime = datetime.now()
    description: Optional[str] = None

class WalletUpdateRequest(BaseModel):
    amount: float
    description: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    wallet_balance: float

class WalletUpdateResponse(BaseModel):
    message: str
    wallet_balance: float
    transaction_id: int
