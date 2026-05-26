from unittest.mock import Mock

from pytest_bdd import given, parsers, scenarios, then, when

import main

scenarios("features/compra_sucesso.feature")


@given(parsers.parse('que existe o produto "{produto}" com estoque'))
def produto_com_estoque(db_connection, produto):
    item = db_connection.execute(
        "SELECT estoque FROM produtos WHERE nome = ?", (produto,)
    ).fetchone()
    assert item["estoque"] > 0


@when(parsers.parse('o cliente compra "{produto}" usando o cupom "{cupom}"'), target_fixture="resposta")
def cliente_compra(client, produto, cupom):
    gateway = Mock()
    gateway.cobrar.return_value = True
    main.app.dependency_overrides[main.get_gateway] = lambda: gateway
    return client.post(
        "/api/comprar",
        json={"produto": produto, "cartao": "4111111111111111", "cupom": cupom},
    )


@then(parsers.parse("a compra deve ser aprovada com valor {valor:f}"))
def compra_aprovada(resposta, valor):
    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["mensagem"] == "Compra aprovada!"
    assert corpo["valor_pago"] == valor
