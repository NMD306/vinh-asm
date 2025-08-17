# src/app/main.py
from decimal import Decimal
from src.models import (
    Product, Category,                  # dataclass Product (Task 5)
    ElectronicProduct, BookProduct, ClothingProduct,  # ABC subclasses
    ShoppingCart, User, ProductBase,    # counters + cart + user
    Address, Order                      # optional: show composition
)

def seed_products():
    """Return (abc_products, dataclass_products)."""
    abc_products = [
        ElectronicProduct("E-001", "Laptop 14\"", Decimal("1099.00"), warranty_months=24, power_watts=65),
        BookProduct("B-001", "Clean Code", Decimal("39.99"), author="Robert C. Martin", isbn="9780132350884"),
        ClothingProduct("C-001", "T-Shirt", Decimal("19.99"), size="L", material="Cotton"),
    ]
    dataclass_products = [
        Product("P-001", "USB Cable", Decimal("9.99"), Category.ELECTRONICS),
        Product("P-002", "Notebook",  Decimal("4.50"), Category.BOOKS),
    ]
    return abc_products, dataclass_products

def seed_users():
    return [
        User("Alice", "alice@example.com", ShoppingCart()),
        User("Bob",   "bob@example.com",   ShoppingCart()),
    ]

def run_demo() -> None:
    # fresh counters each run
    ProductBase.reset_counter()
    User.reset_counter()

    abc_products, dc_products = seed_products()
    users = seed_users()

    # Show counts
    print(f"Total products (ABC-based): {ProductBase.get_total_products()}")  # -> 3
    print(f"Total users: {User.get_total_users()}")                           # -> 2

    # Show polymorphism from the abstract base subclasses
    print("\nCatalog (polymorphic descriptions):")
    for p in abc_products:
        print("•", p.get_description())

    # Put items in carts
    alice, bob = users
    # Alice buys laptop + book
    alice.add_to_cart(abc_products[0], 1)
    alice.add_to_cart(abc_products[1], 2)
    # Bob buys t-shirts + a simple dataclass product (USB cable)
    bob.add_to_cart(abc_products[2], 3)
    bob.add_to_cart(dc_products[0], 1)

    # Display carts (Task 6 display + totals)
    print("\nAlice's cart:\n" + alice.view_cart())
    print("\nBob's cart:\n" + bob.view_cart())
    print(f"\nAlice total: ${alice.checkout()}")
    print(f"Bob total:   ${bob.checkout()}")

    # (Optional) show composition with an Order built from a cart
    addr = Address("10 High St", "Melbourne", "Australia", "3000")
    alice_order = Order.from_cart(alice, addr)
    print(f"\nAlice order total (should match cart): ${alice_order.total}")
    print("Ship to:", alice_order.shipping_address.city)

if __name__ == "__main__":
    run_demo()
