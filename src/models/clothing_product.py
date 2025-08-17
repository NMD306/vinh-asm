from decimal import Decimal
from .product_base import ProductBase
from .category import Category

class ClothingProduct(ProductBase):
    def __init__(self, id: str, name: str, price: Decimal, size: str, material: str):
        super().__init__(id, name, price, Category.FASHION)
        self.size = size
        self.material = material

    def get_description(self) -> str:
        return f"{self.name}, size {self.size}, made of {self.material}"
