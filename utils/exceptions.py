class InventoryError(Exception):
    """Base class for inventory-related errors."""
    pass

class ProductNotFound(InventoryError):
    """Raised when a product with a given id be found."""
    pass

class InvalidProductData(InventoryError):
    """Raised when a product data is invalid."""
    pass