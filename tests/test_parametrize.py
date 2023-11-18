import pytest


def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]


@pytest.mark.parametrize(
    "s,expected",
    [
        ("racecar", True),
        ("hello", False),
        ("A man a plan a canal Panama", True),
        ("", True),
    ],
)
def test_palindrome(s, expected):
    assert is_palindrome(s) == expected
