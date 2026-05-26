# GeekStore - ATS AP2 Projeto Final

Aplicacao web simples de e-commerce feita com FastAPI, SQLite e frontend HTML.
O projeto foi refatorado para permitir testes automatizados com banco temporario
e gateway de pagamento injetavel.

## Como instalar

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

No Linux/macOS:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Como executar a aplicacao

```bash
python app.py
```

Frontend: `http://127.0.0.1:8000`

Documentacao da API: `http://127.0.0.1:8000/docs`

## Como executar os testes locais

Os testes de unidade, integracao com banco temporario, mocks, API via
`TestClient` e BDD rodam direto com:

```bash
python -m pytest --cov=. --cov-fail-under=90
```

Para executar tambem Tavern e Selenium, suba a aplicacao antes e rode com
`LIVE_SERVER=1`:

```bash
python app.py
LIVE_SERVER=1 python -m pytest --cov=. --cov-fail-under=90
```

No GitHub Actions, a pipeline ja inicia a aplicacao em background e executa a
suite completa com a meta minima de 90% de cobertura.
