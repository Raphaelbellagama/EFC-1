from __future__ import annotations

from src.models.order_item import OrderItem
from src.strategies.discount_strategy import ItemDiscountStrategy


class VolumeDiscountStrategy(ItemDiscountStrategy):
    def applies_to(self, item: OrderItem) -> bool:
        return item.quantity >= 3

    def multiplier(self, item: OrderItem) -> float:
        return 0.85
