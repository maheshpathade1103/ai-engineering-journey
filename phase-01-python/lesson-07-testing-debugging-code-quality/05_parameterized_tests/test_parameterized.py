import pytest


def square(number):
    return number * number


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, 4),
        (3, 9),
        (4, 16),
        (5, 25),
        (-2, 4),
        (0, 0)
    ]
)
def test_square(number, expected):
    assert square(number) == expected