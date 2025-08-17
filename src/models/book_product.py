from decimal import Decimal
from .product_base import ProductBase
from .category import Category

class BookProduct(ProductBase):
    def __init__(self, id: str, title: str, price: Decimal, author: str, isbn: str):
        super().__init__(id, title, price, Category.BOOKS)
        self.author = author
        self.isbn = isbn

    def get_description(self) -> str:
        return f"{self.name} by {self.author} (ISBN {self.isbn})"
