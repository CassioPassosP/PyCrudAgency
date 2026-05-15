from dataclasses import dataclass

@dataclass
class ProductsEntity:
    id: int
    name: str
    describe: str
    value: float
    category: str

