from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import cast

from src.models.order import Order
from src.models.order_item import OrderItem
from src.repositories.interfaces import OrderRepository

OrderRow = tuple[int, str, str, float, str, str, str]


class SQLiteOrderRepository(OrderRepository):
    def __init__(self, database_path: str | Path = "loja.db") -> None:
        self._connection = sqlite3.connect(str(database_path))
        self._cursor = self._connection.cursor()
        self._create_table()

    def save(self, order: Order) -> int:
        items_json = json.dumps([item.to_legacy_dict() for item in order.items])
        self._cursor.execute(
            "INSERT INTO ped (cli, itens, tot, st, dt, tp) VALUES (?, ?, ?, ?, ?, ?)",
            (
                order.customer_name,
                items_json,
                order.total,
                order.status,
                order.created_at,
                order.customer_type,
            ),
        )
        self._connection.commit()
        last_row_id = self._cursor.lastrowid
        if last_row_id is None:
            raise RuntimeError("SQLite did not return an order id")
        order_id = int(last_row_id)
        order.id = order_id
        return order_id

    def find_by_id(self, order_id: int) -> Order | None:
        self._cursor.execute("SELECT * FROM ped WHERE id=?", (order_id,))
        row = cast(OrderRow | None, self._cursor.fetchone())
        return self._row_to_order(row) if row is not None else None

    def find_by_customer(self, customer_name: str) -> list[Order]:
        self._cursor.execute("SELECT * FROM ped WHERE cli=?", (customer_name,))
        rows = cast(list[OrderRow], self._cursor.fetchall())
        return [self._row_to_order(row) for row in rows]

    def find_all(self) -> list[Order]:
        self._cursor.execute("SELECT * FROM ped")
        rows = cast(list[OrderRow], self._cursor.fetchall())
        return [self._row_to_order(row) for row in rows]

    def update_status(self, order_id: int, status: str) -> None:
        self._cursor.execute("UPDATE ped SET st=? WHERE id=?", (status, order_id))
        self._connection.commit()

    def close(self) -> None:
        self._connection.close()

    def _create_table(self) -> None:
        self._cursor.execute(
            """CREATE TABLE IF NOT EXISTS ped (
            id INTEGER PRIMARY KEY, cli TEXT, itens TEXT,
            tot REAL, st TEXT, dt TEXT, tp TEXT)"""
        )
        self._connection.commit()

    @staticmethod
    def _row_to_order(row: OrderRow) -> Order:
        items_data = cast(list[dict[str, object]], json.loads(row[2]))
        return Order(
            id=row[0],
            customer_name=row[1],
            items=[OrderItem.from_legacy_dict(item) for item in items_data],
            total=row[3],
            status=row[4],
            created_at=row[5],
            customer_type=row[6],
        )
