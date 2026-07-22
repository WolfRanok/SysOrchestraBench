# Oracle / 造数专用启发式（不进入 Agent 考场 environment/）。

from __future__ import annotations

from copy import deepcopy
from typing import Any, Literal

from mec_core import evaluate

Mode = Literal["delay", "load", "joint"]


def preferred_entry_deployment(scenario: dict[str, Any]) -> list[list[int]]:
    """朴素基线：每种服务的全部实例堆到 preferred entry 节点。"""
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])
    dep = [[0 for _ in range(n_node)] for _ in range(n_svc)]
    for s in range(n_svc):
        k = int(scenario["entry_node_by_service"][s])
        dep[s][k] = int(scenario["demand"][s])
    return dep


def empty_then_spread(scenario: dict[str, Any]) -> list[list[int]]:
    """可行性优先：按资源余量放置实例。"""
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])
    dep = [[0 for _ in range(n_node)] for _ in range(n_svc)]
    cpu = [int(n["cpu"]) for n in scenario["nodes"]]
    gpu = [int(n["gpu"]) for n in scenario["nodes"]]
    mem = [int(n["memory"]) for n in scenario["nodes"]]

    order = sorted(
        range(n_svc),
        key=lambda s: (0 if scenario["services"][s]["is_ai"] else 1, -scenario["demand"][s]),
    )
    for s in order:
        svc = scenario["services"][s]
        prefer = int(scenario["entry_node_by_service"][s])
        for _ in range(int(scenario["demand"][s])):
            cand = []
            for k in range(n_node):
                if (
                    cpu[k] >= svc["cpu"]
                    and gpu[k] >= svc["gpu"]
                    and mem[k] >= svc["memory"]
                ):
                    score = cpu[k] + 10 * gpu[k] + mem[k] / 10.0
                    if k == prefer:
                        score += 50
                    cand.append((score, k))
            if not cand:
                return dep
            cand.sort(reverse=True)
            k = cand[0][1]
            dep[s][k] += 1
            cpu[k] -= int(svc["cpu"])
            gpu[k] -= int(svc["gpu"])
            mem[k] -= int(svc["memory"])
    return dep


def _better(
    mode: Mode,
    d: float,
    load: float,
    cur_d: float,
    cur_l: float,
    anchor_d: float | None = None,
) -> bool:
    eps = 1e-12
    if mode == "delay":
        return d < cur_d - eps or (abs(d - cur_d) <= eps and load < cur_l)
    if mode == "load":
        # 负载优先，但时延不得超过锚点的 1.08 倍
        if anchor_d is not None and d > anchor_d * 1.08 + eps:
            return False
        return load < cur_l - eps or (abs(load - cur_l) <= eps and d < cur_d)
    # joint：严禁时延相对当前解上升；并列时再降负载
    return d < cur_d - eps or (abs(d - cur_d) <= eps and load < cur_l)


def local_search(
    scenario: dict[str, Any],
    start: list[list[int]],
    rounds: int = 200,
    seed: int = 7,
    mode: Mode = "joint",
) -> list[list[int]]:
    """随机搬迁实例；mode=delay|load|joint。"""
    import random

    rng = random.Random(seed)
    best = deepcopy(start)
    best_eval = evaluate(scenario, best)
    if not best_eval["ok"]:
        return best
    best_delay = float(best_eval["total_delay"])
    best_load = float(best_eval["load_balance"])
    anchor_d = best_delay
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])

    cur = deepcopy(best)
    cur_delay = best_delay
    cur_load = best_load
    for _ in range(rounds):
        s = rng.randrange(n_svc)
        sources = [k for k in range(n_node) if cur[s][k] > 0]
        if not sources:
            continue
        src = rng.choice(sources)
        dst = rng.randrange(n_node)
        if dst == src:
            continue
        trial = deepcopy(cur)
        trial[s][src] -= 1
        trial[s][dst] += 1
        ev = evaluate(scenario, trial)
        if not ev["ok"]:
            continue
        d = float(ev["total_delay"])
        load = float(ev["load_balance"])
        if _better(mode, d, load, cur_delay, cur_load, anchor_d):
            cur = trial
            cur_delay = d
            cur_load = load
            if _better(mode, d, load, best_delay, best_load, anchor_d):
                best = deepcopy(trial)
                best_delay = d
                best_load = load
    return best
