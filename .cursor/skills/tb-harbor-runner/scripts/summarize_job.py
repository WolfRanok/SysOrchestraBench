#!/usr/bin/env python3
# 汇总 Harbor jobs/<run>/：reward、exception、trajectory 路径、粗略 step 信息
"""用法:
  python summarize_job.py <jobs-root-or-job-dir>
  # 若传入 jobs/ 目录，取最新一个子目录
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def latest_job(jobs_root: Path) -> Path:
    dirs = [p for p in jobs_root.iterdir() if p.is_dir()]
    if not dirs:
        raise FileNotFoundError(f"no job dirs under {jobs_root}")
    return max(dirs, key=lambda p: p.name)


def first_match(root: Path, name: str) -> Path | None:
    hits = list(root.rglob(name))
    return hits[0] if hits else None


def read_text(path: Path | None) -> str | None:
    if path is None or not path.is_file():
        return None
    return path.read_text(encoding="utf-8", errors="replace").strip()


def count_trajectory_steps(traj: Path | None) -> dict:
    """尽量从 trajectory.json 抽出可观察步数（结构因版本而异，做宽松解析）。"""
    out = {"trajectory": str(traj) if traj else None, "n_entries": None, "n_episodes_meta": None}
    if traj is None or not traj.is_file():
        return out
    try:
        data = json.loads(traj.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        out["parse_error"] = str(e)
        return out

    if isinstance(data, list):
        out["n_entries"] = len(data)
    elif isinstance(data, dict):
        for key in ("steps", "messages", "trajectory", "episodes"):
            if key in data and isinstance(data[key], list):
                out["n_entries"] = len(data[key])
                break
        meta = data.get("metadata") or data.get("agent_result") or {}
        if isinstance(meta, dict) and "n_episodes" in meta:
            out["n_episodes_meta"] = meta.get("n_episodes")
    return out


def summarize(job: Path) -> dict:
    reward = read_text(first_match(job, "reward.txt"))
    exc = first_match(job, "exception.txt")
    traj = first_match(job, "trajectory.json")
    result = first_match(job, "result.json")
    mean = None
    if result and result.is_file():
        try:
            rj = json.loads(result.read_text(encoding="utf-8"))
            mean = rj.get("mean") or rj.get("stats", {}).get("mean")
        except (OSError, json.JSONDecodeError):
            pass

    exc_head = None
    if exc and exc.is_file():
        lines = exc.read_text(encoding="utf-8", errors="replace").splitlines()
        # 取最后几个非空 traceback 类型行做摘要
        for line in reversed(lines):
            s = line.strip()
            if not s or s.startswith("File "):
                continue
            if "Error" in s or s.endswith("Error"):
                exc_head = s[:200]
                break
        if not exc_head and lines:
            exc_head = lines[-1].strip()[:200]

    return {
        "job": str(job),
        "reward": reward,
        "mean": mean,
        "exception_file": str(exc) if exc else None,
        "exception_summary": exc_head,
        "trajectory": count_trajectory_steps(traj),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="汇总 Harbor job 结果")
    parser.add_argument("path", type=Path, help="jobs/ 或具体 job 目录")
    args = parser.parse_args()
    path = args.path.resolve()
    if not path.exists():
        print(f"ERROR: not found: {path}", file=sys.stderr)
        return 2

    # 既可能是 jobs 根，也可能是单个 job
    if (path / "result.json").exists() or list(path.glob("**/reward.txt")):
        job = path
    else:
        job = latest_job(path)

    info = summarize(job)
    print(json.dumps(info, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
