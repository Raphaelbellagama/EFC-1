from __future__ import annotations

from dataclasses import dataclass

from src.models.order import Order


@dataclass(frozen=True)
class OrderEvent:
    name: str
    customer_name: str
    customer_type: str
    message: str
    total: float
    order_id: int | None

    @classmethod
    def from_order(cls, name: str, order: Order, message: str) -> OrderEvent:
        return cls(
            name=name,
            customer_name=order.customer_name,
            customer_type=order.customer_type,
            message=message,
            total=order.total,
            order_id=order.id,
        )
