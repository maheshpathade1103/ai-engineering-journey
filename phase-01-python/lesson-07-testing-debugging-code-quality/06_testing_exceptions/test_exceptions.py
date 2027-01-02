import pytest


def calculate_cost(tokens, price_per_million):
    if tokens < 0:
        raise ValueError("Tokens cannot be negative")

    if price_per_million < 0:
        raise ValueError("Price cannot be negative")

    return (tokens / 1_000_000) * price_per_million


def test_valid_cost():
    result = calculate_cost(1000, 2.0)

    assert result == 0.002


def test_negative_tokens():
    with pytest.raises(ValueError):
        calculate_cost(-100, 2.0)


def test_negative_price():
    with pytest.raises(ValueError):
        calculate_cost(1000, -2.0)


def test_exception_message():
    with pytest.raises(
        ValueError,
        match="Tokens cannot be negative"
    ):
        calculate_cost(-100, 2.0)