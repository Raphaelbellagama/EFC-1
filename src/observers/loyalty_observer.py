from __future__ import annotations

from src.events.order_event import OrderEvent
from src.observers.notification_observer import NotificationObserver


class LoyaltyObserver(NotificationObserver):
    def notify(self, event: OrderEvent) -> None:
        if event.name != "order_delivered":
            return
        if event.customer_type == "vip":
            print(f"Cliente VIP ganhou {int(event.total * 2)} pontos!")
        elif event.customer_type == "corporativo":
            print(f"Cliente corporativo ganhou {int(event.total * 1.5)} pontos!")
        else:
            print(f"Cliente ganhou {int(event.total)} pontos!")
