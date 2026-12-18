import pytest

from src.auth import register


def test_register_valid_user():
    user = register("student@example.com", "password123")

    assert user["email"] == "student@example.com"
    assert user["authenticated"] is True


def test_register_invalid_email():
    with pytest.raises(ValueError):
        register("invalid-email", "password123")


def test_register_short_password():
    with pytest.raises(ValueError):
        register("student@example.com", "123")


def test_register_email_is_normalized():
    user = register(" Student@Example.com ", "password123")

    assert user["email"] == "student@example.com"
