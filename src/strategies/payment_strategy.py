from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.models.order import Order


@dataclass(frozen=True)
class PaymentResult:
    approved: bool
    messages: tuple[str, ...]
    approve_order: bool = False


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, order: Order, amount: float) -> PaymentResult:
        raise NotImplementedError


class CardPaymentStrategy(PaymentStrategy):
    def pay(self, order: Order, amount: float) -> PaymentResult:
        if amount < order.total:
            return PaymentResult(False, ("Valor insuficiente!",))
        return PaymentResult(
            True, ("Processando pagamento com cartao...", "Cartao validado!"), True
        )


class PixPaymentStrategy(PaymentStrategy):
    def pay(self, order: Order, amount: float) -> PaymentResult:
        if amount < order.total:
            return PaymentResult(False, ("Valor insuficiente!",))
        return PaymentResult(True, ("Gerando QR Code PIX...", "PIX recebido!"), True)


class BoletoPaymentStrategy(PaymentStrategy):
    def pay(self, order: Order, amount: float) -> PaymentResult:
        if amount < order.total:
            return PaymentResult(False, ("Valor insuficiente!",))
        return PaymentResult(True, ("Gerando boleto...", "Boleto gerado!"), False)


def default_payment_strategies() -> dict[str, PaymentStrategy]:
    return {
        "cartao": CardPaymentStrategy(),
        "pix": PixPaymentStrategy(),
        "boleto": BoletoPaymentStrategy(),
    }
