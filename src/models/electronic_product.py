from decimal import Decimal
from .product_base import ProductBase
from .category import Category

class ElectronicProduct(ProductBase):
    def __init__(self, id: str, name: str, price: Decimal, warranty_months: int = 12, power_watts: int | None = None):
        super().__init__(id, name, price, Category.ELECTRONICS)
        self.warranty_months = warranty_months
        self.power_watts = power_watts

    def get_description(self) -> str:
        return f"{self.name} with {self.warranty_months}-month warranty, {self.power_watts or 'N/A'}W"
