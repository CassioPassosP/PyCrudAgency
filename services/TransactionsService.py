from dataclasses import dataclass

@dataclass
class Transactions:
    id: int
    value: float
    category: str
    user_id: int
