def test_uppercase():
    assert "python".upper() == "PYTHON"


def test_lowercase():
    assert "PYTHON".lower() == "python"


def test_string_length():
    assert len("AI Engineer") == 11