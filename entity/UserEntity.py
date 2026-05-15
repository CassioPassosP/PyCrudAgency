from dataclasses import dataclass

from entity.OrdersEntity import Orders


@dataclass
class UserEntity:
    id: int
    name: str
    email: str
    Age: int
    orders: Orders


#User1 = User(id=1, nome="Geferson", email="Geferson@gmail.com", Age=50)
