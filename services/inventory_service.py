from typing import List, Dict
from utils.logger import logger
from utils.exceptions import InvalidProductData, ProductNotFound
from repositories.inventory_repository import InventoryRepository
from entities.product import Product

class InventoryService:
    def __init__(self, repository: InventoryRepository):
        self.repository = repository

    def _validate_product(self, p: Product) -> None:
        if not p.name or not p.name.strip():
            raise InvalidProductData("Product name is required.")
        if p.price is None:
            raise InvalidProductData("Product price is required.")
        try:
            price = float(p.price)
            if price < 0:
                raise InvalidProductData("Price must be non-negative.")
        except (TypeError, ValueError):
            raise InvalidProductData("Price must be a number.")

    def add_product(self, product: Product) -> Product:
        self._validate_product(product)
        added = self.repository.add(product)
        logger.info(f"Product added: {product.name} (id={product.id})")
        return added

    def list_products(self) -> List[Product]:
        return self.repository.load_all()

    def get_product(self, product_id: int) -> Product:
        p = self.repository.get(product_id)
        if p is None:
            logger.warning(f"Product not found: id={product_id}")
            raise ProductNotFound(f"Product with id {product_id} not found.")
        return p

    def delete_product(self, product_id: int) -> None:
        ok = self.repository.delete(product_id)
        if not ok:
            logger.warning(f"Attempted delete non-existing product id={product_id}")
            raise ProductNotFound(f"Product with id {product_id} not found.")
        logger.info(f"Product deleted: id={product_id}")

    def update_product(self, product_id: int, fields: Dict) -> Product:
        p = self.repository.get(product_id)
        if p is None:
            raise ProductNotFound(f"Product with id {product_id} not found.")
        # Update allowed fields in a safe manner
        for key, value in fields.items():
            if hasattr(p, key):
                setattr(p, key, value)
        self._validate_product(p)
        updated = self.repository.update(p)
        if updated is None:
            raise ProductNotFound(f"Product with id {product_id} not found.")
        logger.info(f"Product updated: id={product_id}")
        return updated
