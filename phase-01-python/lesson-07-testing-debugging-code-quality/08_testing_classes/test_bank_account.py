import pytest

from bank_account import BankAccount


def test_initial_balance():
    account = BankAccount(1000)

    assert account.get_balance() == 1000


def test_deposit():
    account = BankAccount(1000)

    account.deposit(500)

    assert account.get_balance() == 1500


def test_withdraw():
    account = BankAccount(1000)

    account.withdraw(300)

    assert account.get_balance() == 700


def test_insufficient_balance():
    account = BankAccount(500)

    with pytest.raises(ValueError):
        account.withdraw(1000)


def test_negative_initial_balance():
    with pytest.raises(ValueError):
        BankAccount(-100)