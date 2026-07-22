#!/usr/bin/env python3
# 并行启动 Oracle 与 Agent，日志写入 homework/logs/
"""并行/串行跑 harbor oracle + agent。默认并行。

用法:
  python run_oracle_and_agent.py [task-name]
  python run_oracle_and_agent.py broken-daily-revenue --serial
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
try:
    import env as project_env
except ImportError:
    project_env = None  # type: ignore


def _paths():
    if project_env is not None:
        return (
            Path(project_env.TB3_ROOT),
            Path(project_env.HOMEWORK_TASKS),
            Path(project_env.HOMEWORK_LOGS),
            getattr(project_env, "DEFAULT_AGENT", "terminus-2"),
            getattr(project_env, "DEFAULT_MODEL", "gpt-5.5"),
            getattr(project_env, "ORACLE_AGENT", "oracle"),
        )
    tb3 = ROOT / "terminal-bench-3" / "terminal-bench-3"
    return (
        tb3,
        ROOT / "homework" / "tasks",
        ROOT / "homework" / "logs",
        "terminus-2",
        "gpt-5.5",
        "oracle",
    )


def resolve_task(arg: str, homework_tasks: Path) -> Path:
    p = Path(arg)
    if p.is_dir():
        return p.resolve()
    cand = homework_tasks / arg
    if cand.is_dir():
        return cand.resolve()
    raise FileNotFoundError(f"task not found: {arg}")


def harbor_cmd(
    task: Path,
    agent: str,
    model: str | None,
    job_name: str | None = None,
) -> list[str]:
    # --job-name 避免并行时同一秒撞同一个 jobs/<timestamp> 目录
    cmd = ["harbor", "run", "-p", str(task), "-a", agent]
    if model:
        cmd.extend(["-m", model])
    if job_name:
        cmd.extend(["--job-name", job_name])
    return cmd


def run_one(label, cmd, cwd, log_path, env):
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_f = open(log_path, "w", encoding="utf-8", errors="replace")
    print(f"[{label}] start: {" ".join(cmd)}")
    print(f"[{label}] log: {log_path}")
    proc = subprocess.Popen(
        cmd, cwd=str(cwd), stdout=log_f, stderr=subprocess.STDOUT, env=env, text=True
    )
    return proc, log_f


def wait_proc(label, proc, log_f) -> int:
    code = proc.wait()
    try:
        log_f.close()
    except OSError:
        pass
    print(f"[{label}] exit={code}")
    return code


def main() -> int:
    tb3, homework_tasks, logs, default_agent, default_model, oracle_name = _paths()
    parser = argparse.ArgumentParser(description="parallel or serial oracle+agent")
    parser.add_argument("task", nargs="?", default="broken-daily-revenue")
    parser.add_argument("--serial", action="store_true")
    parser.add_argument("--skip-oracle", action="store_true")
    parser.add_argument("--skip-agent", action="store_true")
    parser.add_argument("--agent", default=default_agent)
    parser.add_argument("--model", default=default_model)
    parser.add_argument("--fail-fast-oracle", action="store_true")
    args = parser.parse_args()
    try:
        task = resolve_task(args.task, homework_tasks)
    except FileNotFoundError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    env = os.environ.copy()
    local_bin = str(Path.home() / ".local" / "bin")
    env["Path"] = local_bin + os.pathsep + env.get("Path", env.get("PATH", ""))
    env["PATH"] = env["Path"]
    env["PYTHONUTF8"] = "1"
    if not args.skip_agent and not env.get("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY missing for agent run", file=sys.stderr)
        return 2
    handles = []
    codes = {}

    def launch(label, agent, model):
        log = logs / f"{label}_{stamp}.txt"
        job_name = f"{label}-{stamp}"
        proc, log_f = run_one(
            label, harbor_cmd(task, agent, model, job_name=job_name), tb3, log, env
        )
        handles.append((label, proc, log_f, log))

    if args.serial or args.skip_oracle or args.skip_agent:
        if not args.skip_oracle:
            launch('oracle', oracle_name, None)
            label, proc, log_f, _ = handles[-1]
            codes["oracle"] = wait_proc(label, proc, log_f)
            if args.fail_fast_oracle and codes["oracle"] != 0:
                print("Oracle failed; skip agent")
                return codes["oracle"]
        if not args.skip_agent:
            launch('agent', args.agent, args.model)
            label, proc, log_f, _ = handles[-1]
            codes["agent"] = wait_proc(label, proc, log_f)
    else:
        print("mode: parallel oracle + agent")
        t0 = time.time()
        launch('oracle', oracle_name, None)
        launch('agent', args.agent, args.model)
        for label, proc, log_f, _ in handles:
            codes[label] = wait_proc(label, proc, log_f)
        print(f"wall_time_sec: {time.time() - t0:.1f}")
    print("--- summary ---")
    for label, _, _, log in handles:
        print(f"{label}: exit={codes.get(label)} log={log}")
    bad = [c for c in codes.values() if c != 0]
    return bad[0] if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
