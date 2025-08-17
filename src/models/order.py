from dataclasses import dataclass
from decimal import Decimal
from typing import List
from src.models.user import User
from src.models.address import Address
from src.models.cart_item import CartItem

@dataclass(slots=True)
class Order:  # Order has-a User, has-a Address, has CartItems
    user: User
    shipping_address: Address
    items: List[CartItem]
    total: Decimal
    status: str = "CREATED"

    @classmethod
    def from_cart(cls, user: User, shipping_address: Address) -> "Order":
        items_snapshot = [CartItem(ci.product, ci.quantity) for ci in user.cart.items()]
        total = user.cart.calculate_total()
        return cls(user=user, shipping_address=shipping_address, items=items_snapshot, total=total)
