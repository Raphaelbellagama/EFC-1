from __future__ import annotations

from src.events.order_event import OrderEvent
from src.observers.notification_observer import NotificationObserver


class AccountManagerObserver(NotificationObserver):
    def notify(self, event: OrderEvent) -> None:
        if event.name == "order_created" and event.customer_type == "corporativo":
            print(f"Notificacao enviada ao gerente de conta de {event.customer_name}")
