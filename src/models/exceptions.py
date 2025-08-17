"""Project-specific exception types for clearer error handling."""

class ShoppingCartError(Exception):
    """Base class for cart-related errors."""

class InvalidQuantityError(ShoppingCartError):
    """Raised when a quantity is zero/negative or otherwise invalid."""

class ProductNotInCartError(ShoppingCartError):
    """Raised when attempting to remove an item that isn't in the cart."""
