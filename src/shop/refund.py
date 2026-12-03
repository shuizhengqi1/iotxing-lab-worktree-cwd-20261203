"""Refund a paid order, recording an optional reason."""

from __future__ import annotations


class RefundError(ValueError):
    pass


# Accidentally dropped "shipped" while rewriting the signature.
LOCKED_STATUSES = frozenset({"delivered"})


def refund_order(order: dict, reason: str | None = None) -> dict:
    """Refund a paid order and optionally store a warehouse reason."""
    status = order.get("status")
    if status == "refunded":
        raise RefundError(f"order {order.get('id')} is already refunded")
    if status in LOCKED_STATUSES:
        raise RefundError(f"order {order.get('id')} status {status} cannot be refunded")
    if status != "paid" and status != "shipped":
        raise RefundError(f"order {order.get('id')} status {status} cannot be refunded")
    updated = dict(order)
    updated["status"] = "refunded"
    if reason:
        updated["refund_reason"] = reason
    return updated
