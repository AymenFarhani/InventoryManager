import json
from pathlib import Path
from threading import Lock
from typing import List, Dict, Optional

from entities.book import Book
from entities.laptop import Laptop
from entities.phone import Phone
from entities.product import Product

DATA_FILE = Path("inventory.json")

# Map type string -> entity class
_TYPE_MAP = {
    "book": Book,
    "laptop": Laptop,
    "phone": Phone
}

class InventoryRepository:
    """
    Simple JSON-file-backed repository. Thread-safe via a Lock (sufficient for CLI).
    """

    def __init__(self, file_path: Path = DATA_FILE):
        self.file_path = file_path
        self._lock = Lock()
        # ensure file exists
        if not self.file_path.exists():
            self._write_file([])

    def _read_file(self) -> List[Dict]:
        with self._lock:
            try:
                with self.file_path.open("r", encoding="utf-8") as f:
                    data = json.load(f)
                    if not isinstance(data, list):
                        return []
                    return data
            except FileNotFoundError:
                return []
            except json.JSONDecodeError:
                # if file corrupted, return empty list (or optionally raise)
                return []

    def _write_file(self, data: List[Dict]) -> None:
        with self._lock:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            with self.file_path.open("w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

    def _next_id(self, records: List[Dict]) -> int:
        if not records:
            return 1
        max_id = max((r.get("id") or 0) for r in records)
        return max_id + 1

    def load_all(self) -> List[Product]:
        raw = self._read_file()
        products: List[Product] = []
        for r in raw:
            type = r.get("type")
            cls = _TYPE_MAP.get(type)
            if cls:
                products.append(cls.from_dict(r))
        return products

    def save_all(self, products: List[Product]) -> None:
        raw = [p.to_dict() for p in products]
        self._write_file(raw)

    #CRUD
    def add(self, product: Product) -> Product:
        records = self._read_file()
        new_id = self._next_id(records)
        product.id = new_id
        records.append(product.to_dict())
        self._write_file(records)
        return product

    def get(self, product_id: int) -> Optional[Product]:
        records = self._read_file()
        for r in records:
            if r.get("id") == product_id:
                cls = _TYPE_MAP.get(r.get("type"))
                if cls:
                    return cls.from_dict(r)
        return None

    def delete(self, product_id: int) -> bool:
        records = self._read_file()
        new_records = [r for r in records if r.get("id") != product_id]
        if len(new_records) == len(records):
            return False
        self._write_file(new_records)
        return True

    def update(self, product: Product) -> Optional[Product]:
        records = self._read_file()
        updated = False
        for i, r in enumerate(records):
            if r.get("id") == product.id:
                records[i] = product.to_dict()
                updated = True
                break
        if not updated:
            return None
        self._write_file(records)
        return product
