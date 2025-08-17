"""User model and convenience methods that delegate to the ShoppingCart."""

from dataclasses import dataclass
from decimal import Decimal
from typing import ClassVar
from .shopping_cart import ShoppingCart
from .product_base import ProductBase

@dataclass(slots=True)
class User:
    """Represents a shopper with a name, email, and a shopping cart."""
    name: str
    email: str
    cart: ShoppingCart

    _user_count: ClassVar[int] = 0  # class-level counter

    def __post_init__(self) -> None:
        """Increment global user counter and perform minimal email validation."""
        type(self)._user_count += 1
        if "@" not in self.email:
            raise ValueError("email must contain '@'")

    @classmethod
    def get_total_users(cls) -> int:
        """Return total number of User instances created."""
        return cls._user_count

    @classmethod
    def reset_counter(cls) -> None:
        """Reset user counter (useful for tests/demos)."""
        cls._user_count = 0

    # --- delegates to the cart ---
    def add_to_cart(self, product: ProductBase, qty: int = 1) -> None:
        """Add `qty` units of a product to this user's cart."""
        self.cart.add_item(product, qty)

    def remove_from_cart(self, product_id: str, qty: int = 1) -> None:
        """Remove `qty` units of a product (by id) from this user's cart."""
        self.cart.remove_item(product_id, qty)

    def view_cart(self) -> str:
        """Return a printable receipt of the cart."""
        return str(self.cart)

    def checkout(self) -> Decimal:
        """Return total due (no payment processing in this assignment)."""
        return self.cart.calculate_total()
