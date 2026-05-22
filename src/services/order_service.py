from __future__ import annotations

from src.events.order_event import OrderEvent
from src.factories.order_factory import OrderFactoryRegistry
from src.models.order import Order
from src.models.order_item import OrderItem
from src.observers.notification_observer import NotificationPublisher
from src.repositories.interfaces import OrderRepository
from src.strategies.discount_strategy import CustomerDiscountStrategy, ItemDiscountStrategy

_STATUS_EVENTS = {
    "aprovado": ("order_approved", "Pedido aprovado!"),
    "enviado": ("order_shipped", "Pedido enviado!"),
    "entregue": ("order_delivered", "Pedido entregue!"),
}


class OrderService:
    def __init__(
        self,
        repository: OrderRepository,
        publisher: NotificationPublisher,
        item_discounts: list[ItemDiscountStrategy],
        customer_discounts: list[CustomerDiscountStrategy],
        factory_registry: OrderFactoryRegistry,
    ) -> None:
        self._repository = repository
        self._publisher = publisher
        self._item_discounts = item_discounts
        self._customer_discounts = customer_discounts
        self._factory_registry = factory_registry

    def create_order(self, customer_name: str, items: list[OrderItem], customer_type: str) -> int:
        total = self._calculate_total(items, customer_type)
        order = self._factory_registry.create(customer_name, items, customer_type, total)
        order_id = self._repository.save(order)
        self._publish(order, "order_created", "Pedido recebido!")
        return order_id

    def get_order(self, order_id: int) -> Order | None:
        return self._repository.find_by_id(order_id)

    def update_status(self, order_id: int, status: str) -> None:
        order = self._repository.find_by_id(order_id)
        if order is None:
            return
        self._repository.update_status(order_id, status)
        order.status = status
        self._publish_status_event(order, status)

    def cancel_order(self, order_id: int) -> None:
        self._repository.update_status(order_id, "cancelado")
        print(f"Pedido {order_id} cancelado")

    def customer_total(self, customer_name: str) -> float:
        return sum(order.total for order in self._repository.find_by_customer(customer_name))

    def _calculate_total(self, items: list[OrderItem], customer_type: str) -> float:
        total = sum(self._calculate_item_total(item) for item in items)
        return total * self._customer_multiplier(customer_type)

    def _calculate_item_total(self, item: OrderItem) -> float:
        multiplier = 1.0
        for strategy in self._item_discounts:
            if strategy.applies_to(item):
                multiplier *= strategy.multiplier(item)
        return item.subtotal() * multiplier

    def _customer_multiplier(self, customer_type: str) -> float:
        for strategy in self._customer_discounts:
            if strategy.applies_to(customer_type):
                return strategy.multiplier()
        return 1.0

    def _publish(self, order: Order, event_name: str, message: str) -> None:
        self._publisher.publish(OrderEvent.from_order(event_name, order, message))

    def _publish_status_event(self, order: Order, status: str) -> None:
        if status in _STATUS_EVENTS:
            event_name, message = _STATUS_EVENTS[status]
            self._publish(order, event_name, message)
