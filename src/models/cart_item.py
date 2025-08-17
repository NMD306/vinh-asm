from dataclasses import dataclass
from decimal import Decimal
from .product_base import ProductBase

@dataclass(slots=True)
class CartItem:
    product: ProductBase
    quantity: int = 1

    @property
    def subtotal(self) -> Decimal:
        return self.product.price * Decimal(self.quantity)

    def __str__(self) -> str:
        return f"- {self.product.name} x{self.quantity}: ${self.subtotal}"
