from __future__ import annotations

from pathlib import Path

import pytest

from legacy import Sis


@pytest.fixture
def sis(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Sis:
    monkeypatch.chdir(tmp_path)
    system = Sis()
    yield system
    system.close()


def test_pedido_normal_calcula_total_corretamente(sis: Sis) -> None:
    itens = [
        {"nome": "produto1", "p": 100, "q": 2, "tipo": "normal"},
        {"nome": "produto2", "p": 50, "q": 1, "tipo": "desc10"},
    ]
    pedido_id = sis.add_ped("Joao Silva", itens, "normal")
    pedido = sis.get_ped(pedido_id)
    assert pedido is not None
    assert pedido["tot"] == pytest.approx(245.0)
    assert pedido["st"] == "pendente"


def test_pix_aprova_pedido_automaticamente(sis: Sis) -> None:
    itens = [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}]
    pedido_id = sis.add_ped("Joao", itens, "normal")
    sis.proc_pag(pedido_id, "pix", 100)
    pedido = sis.get_ped(pedido_id)
    assert pedido is not None
    assert pedido["st"] == "aprovado"


def test_boleto_nao_aprova_automaticamente(sis: Sis) -> None:
    itens = [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}]
    pedido_id = sis.add_ped("Joao", itens, "normal")
    sis.proc_pag(pedido_id, "boleto", 100)
    pedido = sis.get_ped(pedido_id)
    assert pedido is not None
    assert pedido["st"] == "pendente"
