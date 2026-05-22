from __future__ import annotations

from src.events.order_event import OrderEvent
from src.observers.notification_observer import NotificationObserver


class SmsObserver(NotificationObserver):
    def notify(self, event: OrderEvent) -> None:
        if event.customer_type != "vip":
            return
        if event.name == "order_created":
            print(f"SMS enviado para {event.customer_name}: Pedido VIP recebido!")
        if event.name == "order_approved":
            print(f"SMS enviado para {event.customer_name}: Pedido aprovado!")
