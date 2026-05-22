from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.models.order import Order
from src.models.order_item import OrderItem


class OrderFactory(ABC):
    @abstractmethod
    def create(self, customer_name: str, items: list[OrderItem], total: float) -> Order:
        raise NotImplementedError


@dataclass(frozen=True)
class CustomerOrderFactory(OrderFactory):
    customer_type: str

    def create(self, customer_name: str, items: list[OrderItem], total: float) -> Order:
        return Order(
            customer_name=customer_name, customer_type=self.customer_type, items=items, total=total
        )


class OrderFactoryRegistry:
    def __init__(self, factories: dict[str, OrderFactory]) -> None:
        self._factories = factories

    def create(
        self, customer_name: str, items: list[OrderItem], customer_type: str, total: float
    ) -> Order:
        factory = self._factories.get(customer_type, self._factories["normal"])
        return factory.create(customer_name, items, total)


def default_order_factory_registry() -> OrderFactoryRegistry:
    return OrderFactoryRegistry(
        {
            "normal": CustomerOrderFactory("normal"),
            "vip": CustomerOrderFactory("vip"),
            "corporativo": CustomerOrderFactory("corporativo"),
        }
    )
