from pydantic import BaseModel
from datetime import datetime

class Transaction(BaseModel):
    transaction_id: str
    user_id: str
    amount: float
    merchant: str
    country: str
    timestamp: datetime

class RiskResponse(BaseModel):
    transaction_id: str
    risk_score: int
    decision: str
    triggered_rules: list[str]
