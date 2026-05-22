# Loja Verde - EFC 1 PAS

Projeto de refatoração guiada por SOLID, Clean Code e padrões GoF.

## Como rodar

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\activate
python -m pip install -r requirements.txt
pytest -v
pytest --cov=src --cov-report=term-missing --cov-report=html
ruff check .
mypy --strict src/
radon cc src/ -s -a
```

## Estrutura

- `legacy.py`: código legado preservado para referência e comparação.
- `src/models`: entidades de domínio.
- `src/repositories`: interfaces e implementação SQLite.
- `src/services`: casos de uso de pedidos, pagamento, relatórios e estoque.
- `src/strategies`: estratégias de desconto e pagamento.
- `src/observers`: notificações por Observer/Pub-Sub.
- `src/factories`: criação de pedidos por Factory Method.
- `src/extensions`: composição estendida com as três features obrigatórias.
- `tests`: Golden Master, unitários, integração e extensões.

## Padrões GoF usados

1. Repository - `OrderRepository` e `SQLiteOrderRepository`.
2. Strategy - descontos e pagamentos.
3. Observer/Pub-Sub - notificações por e-mail, SMS, gerente, fidelidade e WhatsApp.
4. Factory Method - criação de pedidos por tipo de cliente.
5. Chain of Responsibility - validação de itens/estoque.

## Extensões obrigatórias

- Criptomoeda: `src/strategies/crypto_payment_strategy.py`.
- WhatsApp: `src/observers/whatsapp_observer.py`.
- Desconto por volume: `src/strategies/volume_discount_strategy.py`.

As extensões foram adicionadas por novas classes e composição em `src/extensions/extended_composition.py`.
