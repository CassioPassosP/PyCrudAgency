from dataclasses import dataclass

import app
from fastapi import FastAPI
from pydantic import BaseModel

from entity.OrdersEntity import OrdersEntity

class UserController(BaseModel):
    id: int
    name: str
    email: str
    Age: int
    orders: OrdersEntity

@app.get("users/{user_id}")
def read_orders(user_id: int):
    return {"user_id": UserController.orders, "orders": "Exemplo de endpoint GET"}


#User1 = User(id=1, nome="Geferson", email="Geferson@gmail.com", Age=50)
