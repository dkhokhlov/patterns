# python-service fixture

A small Python package used as a fixture for evaluation cases
`python-package-placement` and `typescript-service-refactor` (as a generic
service shape). Not executed by the offline tests.

Layout:

```
src/
  payments/
    __init__.py
    service.py        # process_payment(amount, currency) -> dict
    models.py
tests/
  test_service.py
pyproject.toml
```

The `process_payment` function in `service.py` mixes validation, currency
conversion, and persistence. A refactor candidate: split responsibilities
without changing the public return contract.
