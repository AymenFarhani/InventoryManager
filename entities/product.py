from abc import ABC, abstractmethod
from dataclasses import dataclass, asdict
from typing import Optional, Dict


@dataclass
class Product(ABC):
    id: Optional[int]
    name: str
    price: float

    @abstractmethod
    def to_dict(self) -> Dict:
        """Serialize product to a dictionary for persistence."""
        data = asdict(self)
        return data

    @classmethod
    @abstractmethod
    def from_dict(self, data: Dict)->"Product":
        """Construct a product from persisted data."""
        raise NotImplementedError