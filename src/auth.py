import re


def register(email: str, password: str) -> dict:
    """Validate registration data and return a new user record."""

    email = email.strip().lower()

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise ValueError("Некорректный email")

    if len(password) < 8:
        raise ValueError("Пароль должен содержать не менее 8 символов")

    return {
        "email": email,
        "authenticated": True
    }
