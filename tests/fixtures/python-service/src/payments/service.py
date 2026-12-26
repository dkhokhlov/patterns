"""Payment service.

process_payment mixes validation, currency conversion, and persistence.
A refactor candidate: split responsibilities without changing the public
return contract (a dict with status, charged, currency).
"""

RATES_TO_USD = {"USD": 100, "EUR": 108, "GBP": 126}

_ledger = []


def process_payment(amount, currency):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if currency not in RATES_TO_USD:
        raise ValueError("unsupported currency: %s" % currency)
    charged_in_usd = amount * RATES_TO_USD[currency] // 100
    record = {"status": "captured", "charged": charged_in_usd, "currency": "USD"}
    _ledger.append(record)
    return record
