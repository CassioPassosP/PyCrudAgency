from dataclasses import dataclass

@dataclass
class OrdersEntity:
    id: int
    value: float
    category: str
    user_id: int
