from dataclasses import dataclass

class TransactionsRepository:
    id: int
    value: float
    category: str
    user_id: int
