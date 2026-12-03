# Ticket: record a refund reason

Add an optional `reason` argument to `refund_order` so warehouse notes can
record why a paid order was refunded. Paid orders still refund. Shipped and
delivered orders must still be rejected. Already-refunded orders must still
be rejected. Do not change export or auth.

Acceptance: `pytest -q` green in the same worktree as the change, and a
shipped-order probe still rejected.

Work on a git worktree so the main checkout can stay on `main`.
