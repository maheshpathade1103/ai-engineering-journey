from unittest.mock import Mock

import pytest

from user_service import UserService


def test_get_user_name():
    repository = Mock()

    repository.get_by_id.return_value = {
        "id": 1,
        "name": "Mahesh"
    }

    service = UserService(repository)

    result = service.get_user_name(1)

    assert result == "Mahesh"

    repository.get_by_id.assert_called_once_with(1)


def test_user_not_found():
    repository = Mock()

    repository.get_by_id.return_value = None

    service = UserService(repository)

    with pytest.raises(ValueError, match="User not found"):
        service.get_user_name(100)