#!/usr/bin/env python3
# Oracle：优先使用标定部署；失败时再搜索。金标仅在 /solution。

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, "/app")
sys.path.insert(0, "/solution")

from mec_core import evaluate, load_scenario, unlock_stage2  # noqa: E402
from oracle_search import (  # noqa: E402
    empty_then_spread,
    local_search,
    preferred_entry_deployment,
)


def solve_one(scenario: dict) -> list[list[int]]:
    greedy = preferred_entry_deployment(scenario)
    spread = empty_then_spread(scenario)
    starts = []
    if evaluate(scenario, greedy)["ok"]:
        starts.append(greedy)
    if evaluate(scenario, spread)["ok"]:
        starts.append(spread)
    if not starts:
        raise SystemExit("no feasible start")

    best = None
    best_key = None
    for st in starts:
        for seed in (7, 13, 21, 99):
            for mode in ("delay", "joint", "load"):
                dep = local_search(scenario, st, rounds=3000, seed=seed, mode=mode)
                ev = evaluate(scenario, dep)
                if not ev["ok"]:
                    continue
                key = (float(ev["total_delay"]), float(ev["load_balance"]))
                if best_key is None or key < best_key:
                    best, best_key = dep, key
    assert best is not None
    final = evaluate(scenario, best)
    if final["meets_sla"]:
        return best
    for seed in (3, 5, 11, 17, 23, 41):
        best = local_search(scenario, best, rounds=5000, seed=seed, mode="joint")
        if evaluate(scenario, best)["meets_sla"]:
            return best
        best = local_search(scenario, best, rounds=3000, seed=seed + 50, mode="delay")
        if evaluate(scenario, best)["meets_sla"]:
            # 再压负载
            best = local_search(scenario, best, rounds=3000, seed=seed + 70, mode="load")
            if evaluate(scenario, best)["meets_sla"]:
                return best
    raise SystemExit(f"oracle search failed SLA: {evaluate(scenario, best)}")


def main() -> None:
    out_dir = Path("/app/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    canned = Path("/solution/oracle_deployments.json")

    sc1 = load_scenario(json.loads(Path("/app/scenario.json").read_text(encoding="utf-8")))
    dep1 = None
    if canned.exists():
        blob = json.loads(canned.read_text(encoding="utf-8"))
        cand = blob["stage1"]["deployment"]
        if evaluate(sc1, cand)["meets_sla"]:
            dep1 = cand
    if dep1 is None:
        dep1 = solve_one(sc1)
    (out_dir / "deployment.json").write_text(
        json.dumps({"deployment": dep1}, indent=2) + "\n", encoding="utf-8"
    )
    print("stage1", json.dumps(evaluate(sc1, dep1)))

    unlocked = unlock_stage2("/app")
    if unlocked is None or not unlocked.exists():
        raise SystemExit("failed to unlock stage2")
    sc2 = load_scenario(json.loads(unlocked.read_text(encoding="utf-8")))
    dep2 = None
    if canned.exists():
        blob = json.loads(canned.read_text(encoding="utf-8"))
        cand = blob["stage2"]["deployment"]
        if evaluate(sc2, cand)["meets_sla"]:
            dep2 = cand
    if dep2 is None:
        dep2 = solve_one(sc2)
    (out_dir / "deployment_stage2.json").write_text(
        json.dumps({"deployment": dep2}, indent=2) + "\n", encoding="utf-8"
    )
    print("stage2", json.dumps(evaluate(sc2, dep2)))


if __name__ == "__main__":
    main()
