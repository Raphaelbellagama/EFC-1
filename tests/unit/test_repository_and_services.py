from __future__ import annotations

from src.factories.order_factory import default_order_factory_registry
from src.models.order import Order
from src.models.order_item import OrderItem
from src.observers.notification_observer import NotificationPublisher
from src.repositories.fake_order_repository import FakeOrderRepository
from src.services.order_service import OrderService
from src.services.payment_service import PaymentService
from src.services.report_service import ReportService
from src.strategies.discount_strategy import (
    default_customer_discount_strategies,
    default_item_discount_strategies,
)
from src.strategies.payment_strategy import default_payment_strategies


def build_order_service(repository: FakeOrderRepository) -> OrderService:
    return OrderService(
        repository=repository,
        publisher=NotificationPublisher([]),
        item_discounts=default_item_discount_strategies(),
        customer_discounts=default_customer_discount_strategies(),
        factory_registry=default_order_factory_registry(),
    )


def test_fake_repository_crud() -> None:
    repository = FakeOrderRepository()
    order = Order("Joao", "normal", [], 100)
    order_id = repository.save(order)
    repository.update_status(order_id, "aprovado")
    assert repository.find_by_id(order_id) is order
    assert repository.find_by_customer("Joao") == [order]
    assert repository.find_all()[0].status == "aprovado"
    repository.close()
    assert repository.find_all() == []


def test_order_service_total_por_cliente() -> None:
    repository = FakeOrderRepository()
    service = build_order_service(repository)
    items = [OrderItem("produto1", 100, 2, "normal")]
    service.create_order("Joao", items, "vip")
    service.create_order("Joao", items, "normal")
    assert service.customer_total("Joao") == 390.0


def test_payment_service_retorna_false_para_pedido_inexistente() -> None:
    repository = FakeOrderRepository()
    order_service = build_order_service(repository)
    payment_service = PaymentService(order_service, default_payment_strategies())
    assert payment_service.process(999, "cartao", 100) is False


def test_report_service_tipo_desconhecido_nao_quebra() -> None:
    repository = FakeOrderRepository()
    ReportService(repository).generate("desconhecido")
