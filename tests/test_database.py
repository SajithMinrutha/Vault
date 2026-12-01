import pytest
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

import vault.database.connection as conn
import vault.database.credential_repository as cr
import vault.database.user_repository as ur
from vault.database import Base


@pytest.fixture
def temp_db(monkeypatch):
    engine = create_engine("sqlite:///:memory:")
    TestSession = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)

    monkeypatch.setattr(conn, "SessionLocal", TestSession)
    monkeypatch.setattr(ur, "SessionLocal", TestSession)
    monkeypatch.setattr(cr, "SessionLocal", TestSession)

    test_key = AESGCM.generate_key(bit_length=256)
    monkeypatch.setattr(cr, "get_encryption_key", lambda: test_key)


def test_user_create_and_verify(temp_db):
    assert ur.check_user() is False

    ur.create_user("alice", "master123")
    assert ur.check_user() is True
    assert ur.check_password("master123") is True
    assert ur.check_password("wrong") is False


def test_create_and_get_credential(temp_db):
    cr.create_credential("github.com", "alice", "pass123")
    creds = cr.get_credential_by_website("github.com")

    assert len(creds) == 1
    assert creds[0].user_name == "alice"
    assert cr.get_decrypted_password(creds[0]) == "pass123"


def test_edit_and_delete_credential(temp_db):
    cr.create_credential("github.com", "alice", "pass123")
    cred = cr.get_all_credentials()[0]

    assert cr.edit_credential(cred.id, "alice2", "newpass") is True
    updated = cr.get_credential_by_website("github.com")[0]
    assert updated.user_name == "alice2"
    assert cr.get_decrypted_password(updated) == "newpass"

    assert cr.delete_credential(cred.id) is True
    assert cr.get_all_credentials() == []
    assert cr.delete_credential(999) is False
    assert cr.edit_credential(999, "x", "y") is False
