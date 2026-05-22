from __future__ import annotations

from dataclasses import dataclass
from typing import SupportsFloat, SupportsIndex, cast


@dataclass(frozen=True)
class OrderItem:
    name: str
    price: float
    quantity: int
    discount_type: str

    @classmethod
    def from_legacy_dict(cls, data: dict[str, object]) -> OrderItem:
        return cls(
            name=str(data["nome"]),
            price=float(cast(SupportsFloat, data["p"])),
            quantity=int(cast(SupportsIndex, data["q"])),
            discount_type=str(data["tipo"]),
        )

    def to_legacy_dict(self) -> dict[str, object]:
        return {
            "nome": self.name,
            "p": self.price,
            "q": self.quantity,
            "tipo": self.discount_type,
        }

    def subtotal(self) -> float:
        return self.price * self.quantity
