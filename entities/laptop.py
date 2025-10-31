from dataclasses import dataclass
from typing import Dict
from entities.product import Product

@dataclass
class Laptop(Product):
    brand: str
    ram_gb: int

    def to_dict(self) -> Dict:
        return {
            "type": "laptop",
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "brand": self.brand,
            "ram_gb": self.ram_gb
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Laptop":
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            price=float(data.get("price", 0.0)),
            brand=data.get("brand", ""),
            ram_gb=int(data.get("ram_gb", 0))
        )
