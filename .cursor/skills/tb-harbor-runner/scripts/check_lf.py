#!/usr/bin/env python3
# 检查或修复任务目录内 .sh 的 CRLF（Windows 上 Harbor verifier 常见失败原因）
"""用法:
  python check_lf.py <task-dir>           # 仅检查，有 CRLF 则 exit 1
  python check_lf.py <task-dir> --fix    # 原地改为 LF
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def scan_sh(root: Path) -> list[Path]:
    return sorted(root.rglob("*.sh"))


def has_crlf(path: Path) -> bool:
    return b"\r\n" in path.read_bytes()


def to_lf(path: Path) -> None:
    data = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    path.write_bytes(data)


def main() -> int:
    parser = argparse.ArgumentParser(description="检查/修复 .sh 换行符为 LF")
    parser.add_argument("task_dir", type=Path, help="任务根目录")
    parser.add_argument("--fix", action="store_true", help="将 CRLF 转为 LF")
    args = parser.parse_args()

    root = args.task_dir.resolve()
    if not root.is_dir():
        print(f"ERROR: not a directory: {root}", file=sys.stderr)
        return 2

    bad: list[Path] = []
    for sh in scan_sh(root):
        if has_crlf(sh):
            bad.append(sh)
            if args.fix:
                to_lf(sh)
                print(f"fixed LF: {sh}")

    if not bad:
        print(f"OK: all .sh are LF under {root}")
        return 0

    if args.fix:
        print(f"fixed {len(bad)} file(s)")
        return 0

    print("CRLF found in:")
    for p in bad:
        print(f"  {p}")
    print("Re-run with --fix to convert.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
