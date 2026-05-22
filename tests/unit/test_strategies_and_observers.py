from __future__ import annotations

import pytest

from src.events.order_event import OrderEvent
from src.models.order import Order
from src.models.order_item import OrderItem
from src.observers.email_observer import EmailObserver
from src.observers.loyalty_observer import LoyaltyObserver
from src.observers.notification_observer import NotificationPublisher
from src.observers.sms_observer import SmsObserver
from src.strategies.discount_strategy import default_item_discount_strategies
from src.strategies.payment_strategy import (
    BoletoPaymentStrategy,
    CardPaymentStrategy,
    PixPaymentStrategy,
)


def test_descontos_padrao_por_tipo_de_item() -> None:
    item = OrderItem(name="produto2", price=50, quantity=2, discount_type="desc10")
    multiplier = 1.0
    for strategy in default_item_discount_strategies():
        if strategy.applies_to(item):
            multiplier *= strategy.multiplier(item)
    assert item.subtotal() * multiplier == pytest.approx(90.0)


def test_estrategias_de_pagamento() -> None:
    order = Order("Joao", "normal", [], 100)
    assert CardPaymentStrategy().pay(order, 100).approve_order is True
    assert PixPaymentStrategy().pay(order, 100).approve_order is True
    assert BoletoPaymentStrategy().pay(order, 100).approve_order is False
    assert CardPaymentStrategy().pay(order, 50).approved is False


def test_observers_publicam_mensagens(capsys: pytest.CaptureFixture[str]) -> None:
    order = Order("Maria", "vip", [], 100, id=1)
    event = OrderEvent.from_order("order_approved", order, "Pedido aprovado!")
    NotificationPublisher([EmailObserver(), SmsObserver()]).publish(event)
    saida = capsys.readouterr().out
    assert "Email enviado para Maria: Pedido aprovado!" in saida
    assert "SMS enviado para Maria: Pedido aprovado!" in saida


def test_loyalty_observer_por_tipo_de_cliente(capsys: pytest.CaptureFixture[str]) -> None:
    observer = LoyaltyObserver()
    for customer_type in ["normal", "vip", "corporativo"]:
        order = Order("Cliente", customer_type, [], 100, id=1)
        observer.notify(OrderEvent.from_order("order_delivered", order, "Pedido entregue!"))
    saida = capsys.readouterr().out
    assert "Cliente ganhou 100 pontos!" in saida
    assert "Cliente VIP ganhou 200 pontos!" in saida
    assert "Cliente corporativo ganhou 150 pontos!" in saida
