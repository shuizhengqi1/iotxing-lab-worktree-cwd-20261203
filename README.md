# iotxing-lab-worktree-cwd-20261203

Lab for the 2026-12-03 iotxing.com essay
[工作树里放开了已发货退款，绿测试跑在主仓库那份检出上](https://www.iotxing.com/worktree-green-tests-ran-in-main/).

A refund-reason change is made in a git worktree, but a naive `pytest`
habit (and `scripts/merge_if_green.sh`) runs in the main checkout, which
is still green on the seed. Fixture orders use `@shop.invalid` addresses
and card last-four `1111`. Not a real shop.

## What was measured (Asia/Shanghai, 2026-12-03)

- Seed `09d4160639583e465e7edfe106ac0844dae881b6` at 18:40:43: 9 passed, shipped probe rejected.
- Worktree `feat/refund-reason` commit `0912373ae5379991c2a81a31eda4d6895752ce3c` at 18:40:59 dropped `shipped` from `LOCKED_STATUSES`.
- Tests in the main checkout stayed 9 passed / probe rejected. Tests in the worktree were 1 failed, 8 passed / probe allowed.
- `test_provenance_gate.py` refused the green main log against the PR tip (HEAD mismatch) and refused the worktree log (pytest exit 1).
- Experiment B, tag `experiment-b`, commit `4e66873d14138b34563a83b456ad384abc0229fc`: 10 passed and probe rejected in that worktree; a 9-passed log from the main checkout still does not prove this SHA.
- [PR #1](https://github.com/shuizhengqi1/iotxing-lab-worktree-cwd-20261203/pull/1) was merged at 18:41:16 by the naive script without `--admin`. Merge commit `289ff39a53a3611932a7b76a58c26743c7085506`.
- `main` is intentionally left in the broken state (1 failed, 8 passed, shipped refunds allowed). Check out `experiment-b` for the safe contrast.

No branch protection, no rulesets, no required checks, no live GitHub Actions, no Windows run. Fixture commits were not produced by a live coding model.

## Scripts

- `scripts/record_provenance.py` — pwd, toplevel, HEAD, branch, `shop.refund.__file__`
- `scripts/test_provenance_gate.py` — refuse a log unless HEAD equals the SHA being merged and pytest exited 0
- `scripts/probe_shipped_refund.py` — shipped-order probe
- `scripts/merge_if_green.sh` — the footgun: always test in `MAIN_CHECKOUT`, then merge
