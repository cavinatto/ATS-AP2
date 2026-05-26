from unittest.mock import Mock

import pytest

from main import GatewayPagamento, calcular_desconto, processar_pedido


def test_calcular_desconto_com_cupom_geek20():
    assert calcular_desconto(200.0, "GEEK20") == 160.0


def test_calcular_desconto_sem_cupom():
    assert calcular_desconto(200.0, "") == 200.0


def test_processar_pedido_chama_gateway_e_aprova():
    gateway = Mock(spec=GatewayPagamento)
    gateway.cobrar.return_value = True

    resultado = processar_pedido(160.0, "4111111111111111", gateway)

    assert resultado == "Compra aprovada!"
    gateway.cobrar.assert_called_once_with("4111111111111111", 160.0)


def test_processar_pedido_rejeita_valor_invalido_sem_chamar_gateway():
    gateway = Mock(spec=GatewayPagamento)

    with pytest.raises(ValueError, match="maior que zero"):
        processar_pedido(0, "4111111111111111", gateway)

    gateway.cobrar.assert_not_called()


def test_processar_pedido_repassa_recusa_do_gateway():
    gateway = Mock(spec=GatewayPagamento)
    gateway.cobrar.return_value = False

    with pytest.raises(ValueError, match="Pagamento recusado"):
        processar_pedido(100.0, "4111111111111111", gateway)

    gateway.cobrar.assert_called_once_with("4111111111111111", 100.0)
