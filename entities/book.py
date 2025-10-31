from dataclasses import dataclass
from typing import Dict
from entities.product import Product

@dataclass
class Book(Product):
    author: str
    pages: int

    def to_dict(self) -> Dict:
        data = {
            "type": "book",
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "author": self.author,
            "pages": self.pages
        }
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "Book":
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            price=float(data.get("price", 0.0)),
            author=data.get("author", ""),
            pages=int(data.get("pages", 0))
        )
