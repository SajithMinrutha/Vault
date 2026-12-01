import json

import pytest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from typer.testing import CliRunner

import vault.cli as cli
import vault.core.manager as mgr
import vault.database as db
import vault.database.connection as conn
import vault.database.credential_repository as cr
import vault.database.user_repository as ur

runner = CliRunner()


@pytest.fixture
def isolated_cli(monkeypatch, tmp_path):
    engine = create_engine("sqlite:///:memory:")
    TestSession = sessionmaker(bind=engine)
    db.Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(conn, "engine", engine)
    monkeypatch.setattr(conn, "SessionLocal", TestSession)
    monkeypatch.setattr(ur, "SessionLocal", TestSession)
    monkeypatch.setattr(cr, "SessionLocal", TestSession)
    monkeypatch.setattr(cli, "init_db", lambda: None)

    test_key = AESGCM.generate_key(bit_length=256)
    monkeypatch.setattr(cr, "get_encryption_key", lambda: test_key)
    monkeypatch.setattr(mgr, "copy_to_clipboard", lambda text: None)
    monkeypatch.chdir(tmp_path)
    return tmp_path


def test_cli_gen(isolated_cli):
    runner.invoke(cli.app, ["init"], input="alice\nmaster123\nmaster123\n")
    result = runner.invoke(cli.app, ["gen"])
    assert result.exit_code == 0
    assert "Generated Password:" in result.output


def test_cli_init_and_crud(isolated_cli):
    res = runner.invoke(cli.app, ["init"], input="alice\nmaster123\nmaster123\n")
    assert res.exit_code == 0
    assert "Vault initialized successfully!" in res.output

    res = runner.invoke(cli.app, ["add", "github.com", "alice", "secret123"])
    assert res.exit_code == 0
    assert "Credential added." in res.output

    res = runner.invoke(cli.app, ["get", "github.com"], input="master123\n")
    assert res.exit_code == 0
    assert "secret123" in res.output

    res = runner.invoke(cli.app, ["list"], input="master123\n")
    assert res.exit_code == 0
    assert "github.com" in res.output
    assert "secret123" in res.output

    res = runner.invoke(cli.app, ["edit", "github.com", "alice2", "newsecret"], input="master123\n")
    assert res.exit_code == 0
    assert "Credential updated." in res.output

    res = runner.invoke(cli.app, ["export"], input="master123\n")
    assert res.exit_code == 0
    export_file = isolated_cli / "vault_export.json"
    assert export_file.exists()
    data = json.loads(export_file.read_text())
    assert data == [{"website": "github.com", "user_name": "alice2", "password": "newsecret"}]

    res = runner.invoke(cli.app, ["remove", "github.com"], input="master123\n")
    assert res.exit_code == 0
    assert "Credential removed." in res.output
