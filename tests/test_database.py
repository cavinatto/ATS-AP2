import sqlite3

import main


def test_fixture_usa_banco_temporario(db_path, db_connection):
    assert main.get_db_path() == str(db_path)

    produtos = db_connection.execute("SELECT nome FROM produtos ORDER BY nome").fetchall()

    assert [produto["nome"] for produto in produtos] == ["monitor", "mouse", "teclado"]


def test_get_db_path_normaliza_sqlite_absoluto_no_linux(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:////tmp/test.db")
    monkeypatch.setattr(main.os, "name", "posix")

    assert main.get_db_path() == "/tmp/test.db"


def test_teardown_remove_banco_temporario(tmp_path, monkeypatch):
    path = tmp_path / "isolado.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{path}")
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE exemplo (id INTEGER PRIMARY KEY)")
    conn.close()

    assert path.exists()
    path.unlink()
    assert not path.exists()


def test_init_db_insere_catalogo_padrao_quando_vazio(tmp_path, monkeypatch):
    path = tmp_path / "novo.db"
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{path}")

    main.init_db()

    conn = sqlite3.connect(path)
    total = conn.execute("SELECT count(*) FROM produtos").fetchone()[0]
    conn.close()
    assert total == 2
