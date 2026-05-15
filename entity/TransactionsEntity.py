from dataclasses import dataclass

@dataclass
class TransactionsEntity:
    id: int
    value: float
    category: str
    user_id: int
