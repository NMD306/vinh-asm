"""Text-based (CLI) UI for the Online Shopping System.

Features:
- browse products
- add/remove items with friendly errors
- view cart / checkout
"""

from decimal import Decimal
from typing import Dict

from src.models import (
    ElectronicProduct, BookProduct, ClothingProduct,
    ShoppingCart, User, Address, Order, ProductBase
)
from src.models.exceptions import InvalidQuantityError, ProductNotInCartError


# ----- Seed a small catalog (ABC-based products) -----
def seed_catalog() -> Dict[str, ProductBase]:
    products = [
        ElectronicProduct("E-001", 'Laptop 14"', Decimal("1099.00"), warranty_months=24, power_watts=65),
        BookProduct("B-001", "Clean Code", Decimal("39.99"), author="Robert C. Martin", isbn="9780132350884"),
        ClothingProduct("C-001", "T-Shirt", Decimal("19.99"), size="L", material="Cotton"),
    ]
    return {p.id: p for p in products}


# ----- Helpers -----
def print_header(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def list_products(catalog: Dict[str, ProductBase]) -> None:
    print_header("PRODUCT CATALOG")
    for p in catalog.values():
        desc = getattr(p, "get_description", lambda: p.name)()
        print(f"{p.id:>6}  ${p.price:>8}  {desc}")


def list_cart(user: User) -> None:
    print_header(f"{user.name}'s CART")
    print(user.view_cart())


def prompt_qty(default: int = 1) -> int:
    raw = input(f"Quantity [{default}]: ").strip()
    if not raw:
        return default
    try:
        q = int(raw)
        if q <= 0:
            raise ValueError
        return q
    except ValueError:
        print("Invalid quantity. Using 1.")
        return 1


# ----- Main loop -----
def main() -> None:
    catalog = seed_catalog()
    user = User("Demo User", "demo@example.com", ShoppingCart())

    actions = {
        "1": "Browse products",
        "2": "Add to cart",
        "3": "Remove from cart (by ID)",
        "4": "View cart",
        "5": "Checkout",
        "0": "Quit",
    }

    try:
        while True:
            print_header("ONLINE SHOP (CLI)")
            for k, v in actions.items():
                print(f"[{k}] {v}")

            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                list_products(catalog)

            elif choice == "2":
                list_products(catalog)
                pid = input("\nEnter product ID to add: ").strip()
                product = catalog.get(pid)
                if not product:
                    print("No product with that ID.")
                    continue
                qty = prompt_qty(1)
                try:
                    user.add_to_cart(product, qty)
                    print(f"Added {qty} x {product.name}.")
                except InvalidQuantityError as e:
                    print(f"Error: {e}")

            elif choice == "3":
                if not user.cart.items():
                    print("Your cart is empty.")
                    continue
                list_cart(user)
                pid = input("\nEnter product ID to remove: ").strip()
                qty = prompt_qty(1)
                try:
                    user.remove_from_cart(pid, qty)
                    print(f"Removed {qty} of {pid} (or deleted if qty exceeded).")
                except (InvalidQuantityError, ProductNotInCartError) as e:
                    print(f"Error: {e}")

            elif choice == "4":
                list_cart(user)

            elif choice == "5":
                if not user.cart.items():
                    print("Your cart is empty.")
                    continue
                list_cart(user)
                confirm = input("\nProceed to checkout? [y/N]: ").strip().lower()
                if confirm == "y":
                    addr = Address("10 High St", "Melbourne", "Australia", "3000")
                    order = Order.from_cart(user, addr)
                    print_header("CHECKOUT COMPLETE")
                    print(f"Order total: ${order.total}")
                    print(f"Ship to: {order.shipping_address.street}, {order.shipping_address.city}")
                    user.cart.clear()  # empty cart after checkout
                else:
                    print("Checkout cancelled.")

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Try again.")

            input("\nPress Enter to continue...")
    except KeyboardInterrupt:
        print("\nInterrupted. Goodbye!")


if __name__ == "__main__":
    main()
