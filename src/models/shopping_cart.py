"""Shopping cart model: add/remove items, compute totals, and render receipts."""

from decimal import Decimal
from typing import Dict, Iterable
from .cart_item import CartItem
from .product_base import ProductBase
from .exceptions import InvalidQuantityError, ProductNotInCartError

class ShoppingCart:
    """Mutable shopping cart composed of CartItem entries keyed by product id."""

    def __init__(self) -> None:
        """Initialize an empty cart."""
        self._items: Dict[str, CartItem] = {}

    # ---------- core operations ----------
    def add_item(self, product: ProductBase, qty: int = 1) -> None:
        """Add `qty` units of `product` to the cart.

        Args:
            product: The product to add.
            qty: Number of units (> 0).

        Raises:
            InvalidQuantityError: If `qty` <= 0.
        """
        if qty <= 0:
            raise InvalidQuantityError("Quantity must be positive.")
        item = self._items.get(product.id)
        if item:
            item.quantity += qty
        else:
            self._items[product.id] = CartItem(product, qty)

    def remove_item(self, product_id: str, qty: int = 1) -> None:
        """Remove `qty` units of the product; delete entry if it hits zero.

        Args:
            product_id: ID of the product to remove.
            qty: Number of units (> 0).

        Raises:
            InvalidQuantityError: If `qty` <= 0.
            ProductNotInCartError: If the product isn't in the cart.
        """
        if qty <= 0:
            raise InvalidQuantityError("Quantity must be positive.")
        if product_id not in self._items:
            raise ProductNotInCartError(f"Product {product_id!r} is not in the cart.")
        item = self._items[product_id]
        if qty >= item.quantity:
            del self._items[product_id]
        else:
            item.quantity -= qty

    def clear(self) -> None:
        """Remove all items from the cart."""
        self._items.clear()

    # ---------- queries/helpers ----------
    def items(self) -> Iterable[CartItem]:
        """Return a snapshot list of the current cart items."""
        return list(self._items.values())

    def calculate_total(self) -> Decimal:
        """Compute the total price (sum of item subtotals) as Decimal."""
        return sum((ci.subtotal for ci in self._items.values()), Decimal("0"))

    def __str__(self) -> str:
        """Human-readable receipt with line items and total."""
        if not self._items:
            return "(empty cart)"
        lines = [f"- {ci.product.name} x{ci.quantity}: ${ci.subtotal}" for ci in self._items.values()]
        lines.append(f"TOTAL: ${self.calculate_total()}")
        return "\n".join(lines)
