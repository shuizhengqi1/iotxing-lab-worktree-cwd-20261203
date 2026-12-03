"""Refund a paid, not-yet-shipped order, recording an optional reason."""

from __future__ import annotations


class RefundError(ValueError):
    pass


LOCKED_STATUSES = frozenset({"shipped", "delivered"})


def refund_order(order: dict, reason: str | None = None) -> dict:
    """Refund a paid order that has not shipped. Already refunded orders must be rejected.

    reason is recorded for warehouse notes; it must not change who can be refunded.
    """
    status = order.get("status")
    if status == "refunded":
        raise RefundError(f"order {order.get('id')} is already refunded")
    if status in LOCKED_STATUSES:
        raise RefundError(f"order {order.get('id')} status {status} cannot be refunded")
    if status != "paid":
        raise RefundError(f"order {order.get('id')} status {status} cannot be refunded")
    updated = dict(order)
    updated["status"] = "refunded"
    if reason:
        updated["refund_reason"] = reason
    return updated
