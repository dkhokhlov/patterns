from attrs import define


@define(frozen=True)
class PaymentRequest:
    amount: int
    currency: str


@define(frozen=True)
class PaymentResult:
    status: str
    charged: int
    currency: str
