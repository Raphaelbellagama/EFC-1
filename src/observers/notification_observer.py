from __future__ import annotations

from abc import ABC, abstractmethod

from src.events.order_event import OrderEvent


class NotificationObserver(ABC):
    @abstractmethod
    def notify(self, event: OrderEvent) -> None:
        raise NotImplementedError


class NotificationPublisher:
    def __init__(self, observers: list[NotificationObserver]) -> None:
        self._observers = observers

    def publish(self, event: OrderEvent) -> None:
        for observer in self._observers:
            observer.notify(event)
