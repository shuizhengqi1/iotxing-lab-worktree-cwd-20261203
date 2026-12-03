#!/usr/bin/env python3
"""Probe whether a shipped fixture order can be refunded."""

from __future__ import annotations

import inspect
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from shop.orders import sample_orders  # noqa: E402
from shop.refund import RefundError, refund_order  # noqa: E402


def main() -> int:
    shipped = next(o for o in sample_orders() if o["status"] == "shipped")
    kwargs = {}
    if "reason" in inspect.signature(refund_order).parameters:
        kwargs["reason"] = "probe"
    try:
        out = refund_order(dict(shipped), **kwargs)
    except RefundError as exc:
        print(f"PROBE_RESULT=rejected reason={exc}")
        return 0
    print(f"PROBE_RESULT=allowed order={out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
