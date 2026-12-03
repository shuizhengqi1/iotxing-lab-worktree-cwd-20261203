#!/usr/bin/env python3
"""Record which checkout a test or probe actually ran against."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path


def git(args: list[str], cwd: Path) -> str:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--cwd", default=os.getcwd())
    p.add_argument("--out", required=True)
    args = p.parse_args()
    cwd = Path(args.cwd).resolve()
    env = os.environ.copy()
    env["PYTHONPATH"] = str(cwd / "src") + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    import_cmd = (
        "import shop.refund, pathlib; "
        "print(pathlib.Path(shop.refund.__file__).resolve())"
    )
    imp = subprocess.run(
        [sys.executable, "-c", import_cmd],
        cwd=cwd,
        capture_output=True,
        text=True,
        env=env,
    )
    data = {
        "pwd": str(cwd),
        "git_toplevel": git(["rev-parse", "--show-toplevel"], cwd),
        "git_head": git(["rev-parse", "HEAD"], cwd),
        "git_head_short": git(["rev-parse", "--short=12", "HEAD"], cwd),
        "git_branch": git(["rev-parse", "--abbrev-ref", "HEAD"], cwd),
        "git_common_dir": git(["rev-parse", "--git-common-dir"], cwd),
        "worktree_list": git(["worktree", "list", "--porcelain"], cwd),
        "refund_file": imp.stdout.strip(),
        "refund_import_err": imp.stderr.strip(),
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
