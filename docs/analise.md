# Análise técnica - EFC 1

Este documento complementa o relatório em Word. As evidências reais foram geradas pelo projeto entregue.

## Padrões usados

- Repository: `OrderRepository`, `SQLiteOrderRepository`, `FakeOrderRepository`.
- Strategy: descontos (`ItemDiscountStrategy`, `CustomerDiscountStrategy`, `VolumeDiscountStrategy`) e pagamentos (`PaymentStrategy`, `CryptoPaymentStrategy`).
- Observer/Pub-Sub: `NotificationPublisher` publica eventos para `EmailObserver`, `SmsObserver`, `AccountManagerObserver`, `LoyaltyObserver` e `WhatsAppObserver`.
- Factory Method: `OrderFactory` e `OrderFactoryRegistry` criam pedidos por tipo de cliente.
- Chain of Responsibility: `OrderItemValidator`, `StockValidator` e `QuantityValidator`.

## Evidência de OCP

As extensões foram adicionadas em arquivos próprios:

- `src/strategies/crypto_payment_strategy.py`
- `src/observers/whatsapp_observer.py`
- `src/strategies/volume_discount_strategy.py`
- `src/extensions/extended_composition.py`

O código base permanece dependente de abstrações. A composição estendida registra as novas classes.
