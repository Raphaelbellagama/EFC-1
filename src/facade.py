from __future__ import annotations

from pathlib import Path

from src.composition import ApplicationServices, build_application
from src.models.order_item import OrderItem


class Sis:
    def __init__(self, database_path: str | Path = "loja.db") -> None:
        self._app = build_application(database_path)

    def add_ped(self, n: str, its: list[dict[str, object]], t: str) -> int:
        return self._app.order_service.create_order(n, self._items_from_legacy(its), t.strip())

    def get_ped(self, id: int) -> dict[str, object] | None:
        order = self._app.order_service.get_order(id)
        return order.to_legacy_dict() if order is not None else None

    def upd_st(self, id: int, s: str) -> None:
        self._app.order_service.update_status(id, s)

    def calc_tot_cli(self, n: str) -> float:
        return self._app.order_service.customer_total(n)

    def gerar_rel(self, tipo: str) -> None:
        self._app.report_service.generate(tipo)

    def proc_pag(self, id: int, m: str, vl: float) -> bool:
        return self._app.payment_service.process(id, m, vl)

    def validar_estoque(self, its: list[dict[str, object]]) -> bool:
        return self._app.stock_service.validate(self._items_from_legacy(its))

    def cancelar_pedido(self, id: int) -> None:
        self._app.order_service.cancel_order(id)

    def close(self) -> None:
        self._app.close()

    @staticmethod
    def _items_from_legacy(items: list[dict[str, object]]) -> list[OrderItem]:
        return [OrderItem.from_legacy_dict(item) for item in items]


class PedEspecial:
    """Substitui a herança insegura por composição explícita.

    A classe existe apenas para demonstrar a correção de LSP: ela não herda de Sis e, portanto,
    não promete substituir o comportamento do sistema padrão.
    """

    def __init__(self, services: ApplicationServices) -> None:
        self._services = services
