from __future__ import annotations

from src.services.order_service import OrderService
from src.strategies.payment_strategy import PaymentStrategy


class PaymentService:
    def __init__(self, order_service: OrderService, strategies: dict[str, PaymentStrategy]) -> None:
        self._order_service = order_service
        self._strategies = strategies

    def process(self, order_id: int, payment_method: str, amount: float) -> bool:
        order = self._order_service.get_order(order_id)
        if order is None:
            return False
        strategy = self._strategies.get(payment_method)
        if strategy is None:
            print("Metodo de pagamento invalido!")
            return False
        result = strategy.pay(order, amount)
        for message in result.messages:
            print(message)
        if result.approved and result.approve_order:
            self._order_service.update_status(order_id, "aprovado")
        return result.approved
