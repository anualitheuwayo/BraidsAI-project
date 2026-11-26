from app.core.security import (
    hash_password,
    verify_password
)


def test_password_is_hashed():
    password = "MySecurePassword123"

    hashed_password = hash_password(password)

    # The stored value must not be the original password
    assert hashed_password != password

    # The correct password should be accepted
    assert verify_password(
        password,
        hashed_password
    ) is True

    # A wrong password should be rejected
    assert verify_password(
        "WrongPassword123",
        hashed_password
    ) is False