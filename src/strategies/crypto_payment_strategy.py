from __future__ import annotations

from src.models.order import Order
from src.strategies.payment_strategy import PaymentResult, PaymentStrategy


class CryptoPaymentStrategy(PaymentStrategy):
    fee_rate = 0.02

    def pay(self, order: Order, amount: float) -> PaymentResult:
        required_amount = order.total * (1 + self.fee_rate)
        if amount < required_amount:
            return PaymentResult(False, ("Valor insuficiente para cripto!",))
        return PaymentResult(
            True,
            (
                "Processando pagamento em criptomoeda...",
                "Pagamento em criptomoeda confirmado!",
            ),
            True,
        )
