# src/models/product_base.py
from abc import ABC, abstractmethod
from decimal import Decimal
from typing import ClassVar
from .category import Category

class ProductBase(ABC):
    _product_count: ClassVar[int] = 0

    def __init__(self, id: str, name: str, price: Decimal, category: Category) -> None:
        self.id = id
        self.name = name
        self.price = price
        self.category = category

        # increment the *shared* base-class counter (not per-subclass)
        ProductBase._product_count += 1

    @classmethod
    def get_total_products(cls) -> int:
        return ProductBase._product_count  # return the shared counter

    @classmethod
    def reset_counter(cls) -> None:
        ProductBase._product_count = 0

    @abstractmethod
    def get_description(self) -> str:
        ...

    def __str__(self) -> str:
        return f"{self.name} (${self.price})"
