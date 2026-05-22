from __future__ import annotations

from abc import ABC, abstractmethod

from src.models.order import Order


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> int:
        raise NotImplementedError

    @abstractmethod
    def find_by_id(self, order_id: int) -> Order | None:
        raise NotImplementedError

    @abstractmethod
    def find_by_customer(self, customer_name: str) -> list[Order]:
        raise NotImplementedError

    @abstractmethod
    def find_all(self) -> list[Order]:
        raise NotImplementedError

    @abstractmethod
    def update_status(self, order_id: int, status: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def close(self) -> None:
        raise NotImplementedError
