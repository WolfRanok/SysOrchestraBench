# -*- coding: utf-8 -*-
"""从 Harbor trajectory.json 提取步数；有效 step = Agent 与环境交互轮次。

用法:
  python inspect_trajectory.py <job-dir-or-trajectory.json>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# 不算作「与环境交互」的工具（交卷确认等）
NON_ENV_TOOLS = frozenset({"mark_task_complete"})


def find_traj(path: Path) -> Path:
    if path.is_file() and path.name == "trajectory.json":
        return path
    hits = list(path.rglob("trajectory.json"))
    if not hits:
        raise FileNotFoundError(f"no trajectory.json under {path}")
    return hits[0]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def interaction_rounds(data: dict | list) -> dict:
    """有效 step = source=agent 且至少一次非 mark_task_complete 的 tool_call。"""
    entries: list = []
    if isinstance(data, list):
        entries = data
    elif isinstance(data, dict):
        for key in ("steps", "messages", "trajectory", "episodes", "history"):
            if isinstance(data.get(key), list):
                entries = data[key]
                break

    rounds: list[dict] = []
    complete_only = 0
    for item in entries:
        if not isinstance(item, dict):
            continue
        if item.get("source") != "agent":
            continue
        tcs = item.get("tool_calls") or []
        env = [tc for tc in tcs if tc.get("function_name") not in NON_ENV_TOOLS]
        if not env:
            if any(tc.get("function_name") in NON_ENV_TOOLS for tc in tcs):
                complete_only += 1
            continue
        cmds = []
        for tc in env:
            ks = (tc.get("arguments") or {}).get("keystrokes") or ""
            first = ks.strip().split("\n")[0][:120] if ks.strip() else tc.get("function_name")
            cmds.append(first)
        rounds.append(
            {
                "step_id": item.get("step_id"),
                "n_tool_calls": len(env),
                "first_commands": cmds[:6],
            }
        )

    return {
        "interaction_rounds": len(rounds),
        "traj_entries": len(entries),
        "mark_complete_only_steps": complete_only,
        "rounds": rounds,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="检查 trajectory；主指标=交互轮次")
    parser.add_argument("path", type=Path, help="job 目录或 trajectory.json")
    args = parser.parse_args()
    path = args.path.resolve()

    try:
        traj = find_traj(path)
    except FileNotFoundError as e:
        print(json.dumps({"error": str(e)}, ensure_ascii=False, indent=2))
        return 1

    data = load_json(traj)
    out = {"trajectory": str(traj), **interaction_rounds(data)}
    # 作业主指标别名
    out["effective_steps"] = out["interaction_rounds"]

    reward_files = list(traj.parent.rglob("reward.txt"))
    if path.is_dir():
        reward_files = reward_files or list(path.rglob("reward.txt"))
    if reward_files:
        out["reward"] = reward_files[0].read_text(encoding="utf-8", errors="replace").strip()

    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
