import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        pytest.param("a@b.co", True, id="valid-short-address"),
        pytest.param("qa@sub.example.org", True, id="valid-multiple-labels"),
        pytest.param("a.example.org", False, id="no-at"),
        pytest.param("a@@b.co", False, id="multiple-at"),
        pytest.param("a@b", False, id="no-domain-dot"),
        pytest.param("a.b@c", False, id="dot-only-in-local-part"),
        pytest.param("@b.co", False, id="empty-local-part"),
        pytest.param("a@test.com", False, id="blocked-domain"),
        pytest.param("a@not-test.com", True, id="different-domain"),
    ],
)
def test_email_specification(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        pytest.param("", "weak", id="empty"),
        pytest.param("abc1234", "weak", id="seven-characters"),
        pytest.param("abcdefgh", "medium", id="eight-letters"),
        pytest.param("12345678", "medium", id="eight-digits"),
        pytest.param("!@#$%^&*", "medium", id="neither-letter-nor-digit"),
        pytest.param("abcdefg1", "strong", id="eight-letter-and-digit"),
        pytest.param("password123", "strong", id="longer-letter-and-digit"),
    ],
)
def test_password_specification(password, expected):
    assert password_strength(password) == expected
