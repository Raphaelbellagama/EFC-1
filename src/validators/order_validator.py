from __future__ import annotations

from src.models.order_item import OrderItem


class OrderItemValidator:
    def __init__(self, next_validator: OrderItemValidator | None = None) -> None:
        self._next = next_validator

    def validate(self, items: list[OrderItem]) -> bool:
        if self._next is None:
            return True
        return self._next.validate(items)


class QuantityValidator(OrderItemValidator):
    def validate(self, items: list[OrderItem]) -> bool:
        valid = all(item.quantity > 0 for item in items)
        return valid and super().validate(items)


class StockValidator(OrderItemValidator):
    def __init__(
        self, stock: dict[str, int], next_validator: OrderItemValidator | None = None
    ) -> None:
        super().__init__(next_validator)
        self._stock = stock

    def validate(self, items: list[OrderItem]) -> bool:
        return self.first_error(items) is None and super().validate(items)

    def first_error(self, items: list[OrderItem]) -> str | None:
        for item in items:
            if item.name not in self._stock:
                return f"Produto {item.name} nao encontrado!"
            if self._stock[item.name] < item.quantity:
                return f"Estoque insuficiente para {item.name}!"
        return None


def default_stock_validator() -> StockValidator:
    return StockValidator({"produto1": 100, "produto2": 50, "produto3": 75}, QuantityValidator())
