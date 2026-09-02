from dataclasses import dataclass
from typing import Optional
from fastapi import FastAPI
from sqlmodel import Field, SQLModel, create_engine, Session

from entity.OrdersEntity import OrdersEntity


@dataclass
class UserEntity:
    id: int
    name: str
    email: str
    Age: int
    orders: OrdersEntity

sqlite_url = "sqlite:///database.db"
engine = create_engine(sqlite_url)

#User1 = User(id=1, nome="Geferson", email="Geferson@gmail.com", Age=50)
