from __future__ import annotations

from src.models.order import Order
from src.repositories.interfaces import OrderRepository


class FakeOrderRepository(OrderRepository):
    def __init__(self) -> None:
        self._orders: dict[int, Order] = {}
        self._next_id = 1

    def save(self, order: Order) -> int:
        order.id = self._next_id
        self._orders[self._next_id] = order
        self._next_id += 1
        return int(order.id)

    def find_by_id(self, order_id: int) -> Order | None:
        return self._orders.get(order_id)

    def find_by_customer(self, customer_name: str) -> list[Order]:
        return [order for order in self._orders.values() if order.customer_name == customer_name]

    def find_all(self) -> list[Order]:
        return list(self._orders.values())

    def update_status(self, order_id: int, status: str) -> None:
        order = self._orders.get(order_id)
        if order is not None:
            order.status = status

    def close(self) -> None:
        self._orders.clear()
