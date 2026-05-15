from dataclasses import dataclass

@dataclass
class Orders:
    id: int
    value: float
    category: str
    user_id: int
