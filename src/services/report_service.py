from __future__ import annotations

from pathlib import Path

from src.models.order import Order
from src.repositories.interfaces import OrderRepository


class ReportService:
    def __init__(self, repository: OrderRepository, output_dir: str | Path = ".") -> None:
        self._repository = repository
        self._output_dir = Path(output_dir)

    def generate(self, report_type: str) -> None:
        if report_type == "vendas":
            self._generate_sales_report()
        if report_type == "clientes":
            self._generate_customer_report()

    def _generate_sales_report(self) -> None:
        orders = self._repository.find_all()
        print("=== RELATORIO DE VENDAS ===")
        total = sum(order.total for order in orders)
        for order in orders:
            self._print_order_line(order)
        print(f"Total Geral: R${total:.2f}")
        self._write_text("rel_vendas.txt", f"Total de vendas: {total}")

    def _generate_customer_report(self) -> None:
        orders = self._repository.find_all()
        seen = self._unique_customers(orders)
        print("=== RELATORIO DE CLIENTES ===")
        for name, customer_type in seen:
            total = self._customer_total(name)
            print(f"Cliente: {name} ({customer_type}) - Total gasto: R${total:.2f}")
        self._write_text("rel_clientes.txt", "".join(f"{name},{tp}\n" for name, tp in seen))

    def _customer_total(self, customer_name: str) -> float:
        return sum(order.total for order in self._repository.find_by_customer(customer_name))

    def _write_text(self, filename: str, content: str) -> None:
        (self._output_dir / filename).write_text(content, encoding="utf-8")

    @staticmethod
    def _print_order_line(order: Order) -> None:
        print(
            f"Pedido #{order.id} - Cliente: {order.customer_name} - "
            f"Total: R${order.total:.2f} - Status: {order.status}"
        )

    @staticmethod
    def _unique_customers(orders: list[Order]) -> list[tuple[str, str]]:
        unique: dict[str, str] = {}
        for order in orders:
            unique.setdefault(order.customer_name, order.customer_type)
        return list(unique.items())
