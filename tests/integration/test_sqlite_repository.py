from __future__ import annotations

from pathlib import Path

from src.models.order import Order
from src.models.order_item import OrderItem
from src.repositories.sqlite_order_repository import SQLiteOrderRepository


def test_sqlite_repository_salva_e_busca(tmp_path: Path) -> None:
    repository = SQLiteOrderRepository(tmp_path / "teste.db")
    order = Order("Joao", "normal", [OrderItem("produto1", 100, 1, "normal")], 100)
    order_id = repository.save(order)
    found = repository.find_by_id(order_id)
    assert found is not None
    assert found.customer_name == "Joao"
    assert found.items[0].name == "produto1"
    repository.close()
