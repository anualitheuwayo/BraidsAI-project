from app.core.security import hash_password, verify_password


def test_password_is_hashed():
    password = "MySecurePassword123"

    hashed_password = hash_password(password)
    assert hashed_password != password

    assert verify_password(
        password,
        hashed_password
    ) is True

    # Wrong password must fail
    assert verify_password(
        "WrongPassword123",
        hashed_password
    ) is False