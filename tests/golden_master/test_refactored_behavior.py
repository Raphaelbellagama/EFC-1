from __future__ import annotations

from pathlib import Path

import pytest

from src.facade import Sis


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


def test_pedido_vip_aplica_desconto_de_5_por_cento(sis: Sis) -> None:
    itens = [{"nome": "produto3", "p": 200, "q": 1, "tipo": "desc20"}]
    pedido_id = sis.add_ped("Maria", itens, "vip")
    pedido = sis.get_ped(pedido_id)
    assert pedido is not None
    assert pedido["tot"] == pytest.approx(152.0)


def test_pedido_corporativo_aplica_desconto_de_10_por_cento(sis: Sis) -> None:
    itens = [{"nome": "produto1", "p": 100, "q": 5, "tipo": "normal"}]
    pedido_id = sis.add_ped("Empresa XYZ", itens, "corporativo")
    pedido = sis.get_ped(pedido_id)
    assert pedido is not None
    assert pedido["tot"] == pytest.approx(450.0)


def test_pagamento_insuficiente_falha(sis: Sis, capsys: pytest.CaptureFixture[str]) -> None:
    pedido_id = sis.add_ped(
        "Joao", [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}], "normal"
    )
    assert sis.proc_pag(pedido_id, "cartao", 50) is False
    assert "Valor insuficiente!" in capsys.readouterr().out


def test_cartao_e_pix_aprovam_pedido(sis: Sis) -> None:
    id_cartao = sis.add_ped(
        "Ana", [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}], "normal"
    )
    id_pix = sis.add_ped("Bia", [{"nome": "produto2", "p": 50, "q": 1, "tipo": "normal"}], "normal")
    assert sis.proc_pag(id_cartao, "cartao", 100) is True
    assert sis.proc_pag(id_pix, "pix", 50) is True
    assert sis.get_ped(id_cartao)["st"] == "aprovado"  # type: ignore[index]
    assert sis.get_ped(id_pix)["st"] == "aprovado"  # type: ignore[index]


def test_boleto_nao_aprova_automaticamente(sis: Sis) -> None:
    pedido_id = sis.add_ped(
        "Joao", [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}], "normal"
    )
    assert sis.proc_pag(pedido_id, "boleto", 100) is True
    assert sis.get_ped(pedido_id)["st"] == "pendente"  # type: ignore[index]


def test_metodo_de_pagamento_invalido(sis: Sis, capsys: pytest.CaptureFixture[str]) -> None:
    pedido_id = sis.add_ped(
        "Joao", [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}], "normal"
    )
    assert sis.proc_pag(pedido_id, "dinheiro", 100) is False
    assert "Metodo de pagamento invalido!" in capsys.readouterr().out


def test_atualizacao_status_cancelamento_e_relatorios(
    sis: Sis, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    pedido_id = sis.add_ped(
        "Joao", [{"nome": "produto1", "p": 100, "q": 1, "tipo": "normal"}], "normal"
    )
    sis.upd_st(pedido_id, "enviado")
    sis.upd_st(pedido_id, "entregue")
    sis.cancelar_pedido(pedido_id)
    sis.gerar_rel("vendas")
    sis.gerar_rel("clientes")
    saida = capsys.readouterr().out
    assert "Pedido enviado!" in saida
    assert "Pedido entregue!" in saida
    assert "Pedido 1 cancelado" in saida
    assert "=== RELATORIO DE VENDAS ===" in saida
    assert "=== RELATORIO DE CLIENTES ===" in saida
    assert (tmp_path / "rel_vendas.txt").exists()
    assert (tmp_path / "rel_clientes.txt").exists()


def test_validacao_estoque(sis: Sis, capsys: pytest.CaptureFixture[str]) -> None:
    assert sis.validar_estoque([{"nome": "produto1", "p": 100, "q": 2, "tipo": "normal"}]) is True
    assert sis.validar_estoque([{"nome": "x", "p": 100, "q": 1, "tipo": "normal"}]) is False
    assert "Produto x nao encontrado!" in capsys.readouterr().out
