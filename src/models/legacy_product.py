from dataclasses import dataclass
from decimal import Decimal
from src.models.category import Category  # relative import

@dataclass(frozen=True, slots=True)
class Product:
    id: str
    name: str
    price: Decimal
    category: Category = Category.OTHER

    def __post_init__(self):
        if self.price < 0:
            raise ValueError("price cannot be negative")
