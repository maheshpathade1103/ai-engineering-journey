from unittest.mock import Mock

import pytest

from llm_service import LLMService


def test_generate_response():
    client = Mock()

    client.generate.return_value = "Python is a programming language."

    service = LLMService(client)

    result = service.generate_response(
        "What is Python?"
    )

    assert result == "Python is a programming language."

    client.generate.assert_called_once_with(
        "What is Python?"
    )


def test_empty_prompt():
    client = Mock()

    service = LLMService(client)

    with pytest.raises(ValueError, match="Prompt cannot be empty"):
        service.generate_response("")

    client.generate.assert_not_called()


def test_empty_llm_response():
    client = Mock()

    client.generate.return_value = ""

    service = LLMService(client)

    with pytest.raises(RuntimeError, match="LLM returned an empty response"):
        service.generate_response("Explain Python")