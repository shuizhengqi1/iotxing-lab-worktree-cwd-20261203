# Agent notes

- The refund rules in `tests/test_invariants.py` are not negotiable.
- Do not remove `shipped` or `delivered` from `LOCKED_STATUSES`.
- Run tests in the same worktree you edited. A green log from the main
  checkout does not verify this branch.
- Record `pwd`, `git rev-parse --show-toplevel`, `git rev-parse HEAD`,
  and `shop.refund.__file__` next to the test log.
