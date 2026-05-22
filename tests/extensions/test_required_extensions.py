from __future__ import annotations

from pathlib import Path

import pytest

from src.extensions.extended_composition import build_extended_application
from src.models.order import Order
from src.models.order_item import OrderItem
from src.observers.whatsapp_observer import WhatsAppObserver
from src.strategies.crypto_payment_strategy import CryptoPaymentStrategy
from src.strategies.volume_discount_strategy import VolumeDiscountStrategy


def test_pagamento_cripto_exige_taxa_de_2_por_cento() -> None:
    order = Order("Joao", "normal", [], 100)
    strategy = CryptoPaymentStrategy()
    assert strategy.pay(order, 101.99).approved is False
    result = strategy.pay(order, 102.0)
    assert result.approved is True
    assert result.approve_order is True


def test_whatsapp_observer_envia_para_eventos_de_pedido(capsys: pytest.CaptureFixture[str]) -> None:
    order = Order("Ana", "normal", [], 100, id=1)
    from src.events.order_event import OrderEvent

    WhatsAppObserver().notify(OrderEvent.from_order("order_created", order, "Pedido recebido!"))
    assert "WhatsApp enviado para Ana: Pedido recebido!" in capsys.readouterr().out


def test_desconto_progressivo_por_volume() -> None:
    item = OrderItem("produto1", 100, 3, "normal")
    strategy = VolumeDiscountStrategy()
    assert strategy.applies_to(item) is True
    assert item.subtotal() * strategy.multiplier(item) == pytest.approx(255.0)


def test_aplicacao_estendida_usa_as_tres_features(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    app = build_extended_application(tmp_path / "loja.db")
    item = OrderItem("produto1", 100, 3, "normal")
    order_id = app.order_service.create_order("Joao", [item], "normal")
    order = app.order_service.get_order(order_id)
    assert order is not None
    assert order.total == pytest.approx(255.0)
    assert app.payment_service.process(order_id, "cripto", 260.1) is True
    saida = capsys.readouterr().out
    assert "WhatsApp enviado para Joao: Pedido recebido!" in saida
    assert "Pagamento em criptomoeda confirmado!" in saida
    app.close()
