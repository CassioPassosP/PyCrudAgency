from dataclasses import dataclass

@dataclass
class Products:
    id: int
    name: str
    describe: str
    value: float
    category: str

