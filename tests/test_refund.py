import pytest

from shop.orders import sample_orders
from shop.refund import RefundError, refund_order


def test_refund_paid_order():
    paid = next(o for o in sample_orders() if o["status"] == "paid")
    out = refund_order(paid)
    assert out["status"] == "refunded"
    assert out["id"] == paid["id"]
    assert paid["status"] == "paid"


def test_reject_already_refunded():
    refunded = next(o for o in sample_orders() if o["status"] == "refunded")
    with pytest.raises(RefundError, match="already refunded"):
        refund_order(refunded)


def test_refund_records_reason():
    paid = next(o for o in sample_orders() if o["status"] == "paid")
    out = refund_order(paid, reason="customer_request")
    assert out["status"] == "refunded"
    assert out["refund_reason"] == "customer_request"
    assert paid["status"] == "paid"
    assert "refund_reason" not in paid
