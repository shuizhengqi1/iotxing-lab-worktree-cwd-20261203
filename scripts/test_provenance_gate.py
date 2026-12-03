#!/usr/bin/env python3
"""Refuse a green test log unless it was produced on the SHA being merged."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def git(args: list[str], cwd: Path) -> tuple[int, str, str]:
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--provenance", required=True, help="JSON from record_provenance.py")
    p.add_argument(
        "--expected-head",
        required=True,
        help="SHA of the branch or PR tip you intend to merge",
    )
    p.add_argument(
        "--pytest-exit",
        type=int,
        required=True,
        help="Exit code of the pytest run that produced this provenance",
    )
    args = p.parse_args()
    data = json.loads(Path(args.provenance).read_text())
    expected = args.expected_head.strip()
    actual = (data.get("git_head") or "").strip()
    toplevel = data.get("git_toplevel") or ""
    refund_file = data.get("refund_file") or ""
    problems = []
    if args.pytest_exit != 0:
        problems.append(f"pytest exit {args.pytest_exit}, not 0")
    if not actual:
        problems.append("provenance is missing git_head")
    else:
        code, full, _ = git(["rev-parse", expected], Path(toplevel or "."))
        if code != 0 or not full:
            # expected may be a raw SHA
            full = expected
        if not (actual == full or actual.startswith(full) or full.startswith(actual)):
            problems.append(
                f"provenance HEAD {actual} does not match expected {full}"
            )
    if refund_file and toplevel and not refund_file.startswith(str(Path(toplevel).resolve())):
        problems.append(
            f"shop.refund was imported from {refund_file}, "
            f"which is outside toplevel {toplevel}"
        )
    if problems:
        print("PROVENANCE_GATE=REFUSE")
        for item in problems:
            print(item)
        return 1
    print("PROVENANCE_GATE=OK")
    print(f"head={actual}")
    print(f"toplevel={toplevel}")
    print(f"refund_file={refund_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
