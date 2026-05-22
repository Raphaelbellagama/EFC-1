from __future__ import annotations

from abc import ABC, abstractmethod

from src.models.order_item import OrderItem


class ItemDiscountStrategy(ABC):
    @abstractmethod
    def applies_to(self, item: OrderItem) -> bool:
        raise NotImplementedError

    @abstractmethod
    def multiplier(self, item: OrderItem) -> float:
        raise NotImplementedError


class CustomerDiscountStrategy(ABC):
    @abstractmethod
    def applies_to(self, customer_type: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def multiplier(self) -> float:
        raise NotImplementedError


class ItemTypeDiscountStrategy(ItemDiscountStrategy):
    def __init__(self, discount_type: str, value: float) -> None:
        self._discount_type = discount_type
        self._value = value

    def applies_to(self, item: OrderItem) -> bool:
        return item.discount_type == self._discount_type

    def multiplier(self, item: OrderItem) -> float:
        return self._value


class CustomerTypeDiscountStrategy(CustomerDiscountStrategy):
    def __init__(self, customer_type: str, value: float) -> None:
        self._customer_type = customer_type
        self._value = value

    def applies_to(self, customer_type: str) -> bool:
        return customer_type == self._customer_type

    def multiplier(self) -> float:
        return self._value


def default_item_discount_strategies() -> list[ItemDiscountStrategy]:
    return [
        ItemTypeDiscountStrategy("normal", 1.0),
        ItemTypeDiscountStrategy("frete_gratis", 1.0),
        ItemTypeDiscountStrategy("desc10", 0.90),
        ItemTypeDiscountStrategy("desc20", 0.80),
    ]


def default_customer_discount_strategies() -> list[CustomerDiscountStrategy]:
    return [
        CustomerTypeDiscountStrategy("normal", 1.0),
        CustomerTypeDiscountStrategy("vip", 0.95),
        CustomerTypeDiscountStrategy("corporativo", 0.90),
    ]
