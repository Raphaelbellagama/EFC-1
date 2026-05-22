from __future__ import annotations

from pathlib import Path

from src.composition import ApplicationServices
from src.factories.order_factory import default_order_factory_registry
from src.observers.account_manager_observer import AccountManagerObserver
from src.observers.email_observer import EmailObserver
from src.observers.loyalty_observer import LoyaltyObserver
from src.observers.notification_observer import NotificationPublisher
from src.observers.sms_observer import SmsObserver
from src.observers.whatsapp_observer import WhatsAppObserver
from src.repositories.sqlite_order_repository import SQLiteOrderRepository
from src.services.order_service import OrderService
from src.services.payment_service import PaymentService
from src.services.report_service import ReportService
from src.services.stock_service import StockService
from src.strategies.crypto_payment_strategy import CryptoPaymentStrategy
from src.strategies.discount_strategy import (
    default_customer_discount_strategies,
    default_item_discount_strategies,
)
from src.strategies.payment_strategy import default_payment_strategies
from src.strategies.volume_discount_strategy import VolumeDiscountStrategy
from src.validators.order_validator import default_stock_validator


def build_extended_application(database_path: str | Path = "loja.db") -> ApplicationServices:
    repository = SQLiteOrderRepository(database_path)
    publisher = NotificationPublisher(
        [
            EmailObserver(),
            SmsObserver(),
            AccountManagerObserver(),
            LoyaltyObserver(),
            WhatsAppObserver(),
        ]
    )
    item_discounts = [*default_item_discount_strategies(), VolumeDiscountStrategy()]
    order_service = OrderService(
        repository=repository,
        publisher=publisher,
        item_discounts=item_discounts,
        customer_discounts=default_customer_discount_strategies(),
        factory_registry=default_order_factory_registry(),
    )
    payment_strategies = default_payment_strategies() | {"cripto": CryptoPaymentStrategy()}
    return ApplicationServices(
        order_service=order_service,
        payment_service=PaymentService(order_service, payment_strategies),
        report_service=ReportService(repository),
        stock_service=StockService(default_stock_validator()),
        repository=repository,
    )
