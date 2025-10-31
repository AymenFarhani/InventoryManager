from dataclasses import dataclass
from typing import Dict
from entities.product import Product

@dataclass
class Phone(Product):
    model: str
    os: str

    def to_dict(self) -> Dict:
        return {
            "type": "phone",
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "model": self.model,
            "os": self.os
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Phone":
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            price=float(data.get("price", 0.0)),
            model=data.get("model", ""),
            os=data.get("os", "")
        )
