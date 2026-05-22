from __future__ import annotations

from src.facade import Sis


def main() -> None:
    system = Sis()
    items = [
        {"nome": "produto1", "p": 100, "q": 2, "tipo": "normal"},
        {"nome": "produto2", "p": 50, "q": 1, "tipo": "desc10"},
    ]
    if system.validar_estoque(items):
        order_id = system.add_ped("Joao Silva", items, "normal")
        system.proc_pag(order_id, "cartao", 250)
        system.upd_st(order_id, "enviado")
        system.upd_st(order_id, "entregue")
    system.close()


if __name__ == "__main__":
    main()
