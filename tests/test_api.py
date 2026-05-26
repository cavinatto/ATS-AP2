from unittest.mock import Mock

import main


def test_listar_produtos_retorna_catalogo(client):
    resposta = client.get("/api/produtos")

    assert resposta.status_code == 200
    assert {"nome": "teclado", "preco": 200.0, "estoque": 10} in resposta.json()


def test_comprar_com_sucesso_aplica_desconto_baixa_estoque(client, db_connection):
    gateway = Mock()
    gateway.cobrar.return_value = True
    main.app.dependency_overrides[main.get_gateway] = lambda: gateway

    resposta = client.post(
        "/api/comprar",
        json={"produto": "teclado", "cartao": "4111111111111111", "cupom": "GEEK20"},
    )

    assert resposta.status_code == 200
    assert resposta.json() == {
        "status": "sucesso",
        "mensagem": "Compra aprovada!",
        "valor_pago": 160.0,
    }
    gateway.cobrar.assert_called_once_with("4111111111111111", 160.0)
    estoque = db_connection.execute(
        "SELECT estoque FROM produtos WHERE nome = 'teclado'"
    ).fetchone()[0]
    assert estoque == 9


def test_comprar_produto_inexistente_retorna_404(client):
    resposta = client.post(
        "/api/comprar",
        json={"produto": "cadeira", "cartao": "4111111111111111"},
    )

    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "Produto nao encontrado"


def test_comprar_sem_estoque_retorna_400_sem_chamar_gateway(client):
    gateway = Mock()
    main.app.dependency_overrides[main.get_gateway] = lambda: gateway

    resposta = client.post(
        "/api/comprar",
        json={"produto": "monitor", "cartao": "4111111111111111"},
    )

    assert resposta.status_code == 400
    assert resposta.json()["detail"] == "Sem estoque"
    gateway.cobrar.assert_not_called()


def test_comprar_pagamento_recusado_nao_baixa_estoque(client, db_connection):
    gateway = Mock()
    gateway.cobrar.return_value = False
    main.app.dependency_overrides[main.get_gateway] = lambda: gateway

    resposta = client.post(
        "/api/comprar",
        json={"produto": "mouse", "cartao": "4000000000000002"},
    )

    assert resposta.status_code == 400
    assert resposta.json()["detail"] == "Pagamento recusado pelo Gateway."
    estoque = db_connection.execute(
        "SELECT estoque FROM produtos WHERE nome = 'mouse'"
    ).fetchone()[0]
    assert estoque == 5


def test_frontend_retorna_html(client):
    resposta = client.get("/")

    assert resposta.status_code == 200
    assert "GeekStore" in resposta.text
