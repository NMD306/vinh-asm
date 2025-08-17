from dataclasses import dataclass
from decimal import Decimal
from .category import Category

@dataclass(slots=True)
class Product:
    id: str
    name: str
    price: Decimal
    category: Category
