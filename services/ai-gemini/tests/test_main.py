from app.main import explain


def test_explain_function() -> None:
    message = explain("2+2?", "4")
    assert "4" in message
