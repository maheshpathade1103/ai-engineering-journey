import pytest


@pytest.fixture
def sample_user():
    return {
        "id": 101,
        "name": "Mahesh",
        "email": "mahesh@example.com"
    }


def test_user_id(sample_user):
    assert sample_user["id"] == 101


def test_user_name(sample_user):
    assert sample_user["name"] == "Mahesh"


def test_user_email(sample_user):
    assert "@" in sample_user["email"]