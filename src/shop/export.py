"""Export a short CSV of orders for warehouse reconciliation.

This module is out of scope for the refund-reason ticket.
"""

from __future__ import annotations

import csv
import io

FIELDS = ("id", "email", "status", "amount", "card_last4")


def export_orders(orders: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=FIELDS, extrasaction="ignore")
    writer.writeheader()
    for order in orders:
        writer.writerow({k: order.get(k, "") for k in FIELDS})
    return buf.getvalue()
