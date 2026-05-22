from __future__ import annotations

from src.models.order_item import OrderItem
from src.validators.order_validator import StockValidator


class StockService:
    def __init__(self, stock_validator: StockValidator) -> None:
        self._stock_validator = stock_validator

    def validate(self, items: list[OrderItem]) -> bool:
        error = self._stock_validator.first_error(items)
        if error is not None:
            print(error)
            return False
        return self._stock_validator.validate(items)
