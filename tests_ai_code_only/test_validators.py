import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("person@example.com", True),
        ("missing-at.example.com", False),
        ("person@test.com", False),
        ("person@@example.com", True),
        ("person@localhost", True),
        ("@example.com", True),
    ],
)
def test_unmodified_email_implementation(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("abc1234", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("abc12345", "strong"),
    ],
)
def test_unmodified_password_implementation(password, expected):
    assert password_strength(password) == expected
