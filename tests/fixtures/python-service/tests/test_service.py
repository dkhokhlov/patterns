from payments.service import process_payment


def test_captures_usd():
    result = process_payment(500, "USD")
    assert result["status"] == "captured"
    assert result["charged"] == 500
    assert result["currency"] == "USD"


def test_converts_eur():
    result = process_payment(100, "EUR")
    assert result["charged"] == 108


def test_rejects_bad_currency():
    import pytest
    with pytest.raises(ValueError):
        process_payment(100, "JPY")
