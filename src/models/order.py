from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from src.models.order_item import OrderItem


@dataclass
class Order:
    customer_name: str
    customer_type: str
    items: list[OrderItem]
    total: float
    status: str = "pendente"
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    id: int | None = None

    def to_legacy_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "cli": self.customer_name,
            "itens": [item.to_legacy_dict() for item in self.items],
            "tot": self.total,
            "st": self.status,
            "dt": self.created_at,
            "tp": self.customer_type,
        }
