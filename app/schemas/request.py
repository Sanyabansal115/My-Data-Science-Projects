from pydantic import BaseModel

class TransactionRequest(BaseModel):
    amount: float
    amount_zscore: float
    txn_per_hour: int
    merchant_usage: int
    category_usage: int
    device_changed: int
    location_changed: int
