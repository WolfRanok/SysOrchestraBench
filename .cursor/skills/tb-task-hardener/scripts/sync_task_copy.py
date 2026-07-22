#!/usr/bin/env python3
# 将 tracks/agent/tasks/<name>（或兼容 homework/tasks）同步到 TB3 tasks/<name>（或反向）
"""用法:
  python sync_task_copy.py broken-daily-revenue
  python sync_task_copy.py broken-daily-revenue --direction to-tb3
  python sync_task_copy.py broken-daily-revenue --direction to-homework
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

# 仓库根：.cursor/skills/tb-task-hardener/scripts → 上溯 4 层
ROOT = Path(__file__).resolve().parents[4]
HOMEWORK = ROOT / "homework" / "tasks"
TB3_TASKS = ROOT / "terminal-bench-3" / "terminal-bench-3" / "tasks"


def sync(src: Path, dst: Path) -> None:
    if not src.is_dir():
        raise FileNotFoundError(f"source missing: {src}")
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)
    print(f"synced: {src} -> {dst}")


def main() -> int:
    parser = argparse.ArgumentParser(description="同步作业题与 TB3 tasks 副本")
    parser.add_argument("task_name", help="任务目录名，如 broken-daily-revenue")
    parser.add_argument(
        "--direction",
        choices=("to-tb3", "to-homework"),
        default="to-tb3",
        help="默认 homework → TB3（作业为权威源）",
    )
    args = parser.parse_args()

    hw = HOMEWORK / args.task_name
    tb = TB3_TASKS / args.task_name

    try:
        if args.direction == "to-tb3":
            sync(hw, tb)
        else:
            sync(tb, hw)
    except FileNotFoundError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
