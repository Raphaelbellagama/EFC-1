from __future__ import annotations

from src.events.order_event import OrderEvent
from src.observers.notification_observer import NotificationObserver


class EmailObserver(NotificationObserver):
    def notify(self, event: OrderEvent) -> None:
        if event.name in {"order_created", "order_approved", "order_shipped", "order_delivered"}:
            print(f"Email enviado para {event.customer_name}: {event.message}")
