# 生成冻结小场景（标定 SLA 用）。运行后写入 environment/scenario.json。
# 时延 + 负载双约束均从「已知好解」标定；规模可调。

from __future__ import annotations

import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK = ROOT / "tasks" / "edge-ms-delay-sla"
TASK_ENV = TASK / "environment"
TASK_SOL = TASK / "solution"
sys.path.insert(0, str(TASK_ENV))
sys.path.insert(0, str(TASK_SOL))

from mec_core import evaluate  # noqa: E402
from oracle_search import (  # noqa: E402
    empty_then_spread,
    local_search,
    preferred_entry_deployment,
)

# Melbourne CBD（来自 NEW_PPO CSV，只作坐标）
EDGE_XY = [
    (-37.81517, 144.97476),
    (-37.809081, 144.96893),
    (-37.815975, 144.955905),
    (-37.812084, 144.967997),
    (-37.817384, 144.959217),
    (-37.811978, 144.962388),
    (-37.812899, 144.959886),
    (-37.815196, 144.96297),
    (-37.815777, 144.970508),
    (-37.817779, 144.955969),
    (-37.814765, 144.969286),
    (-37.812653, 144.956622),
    (-37.815387, 144.968815),
    (-37.812934, 144.952075),
    (-37.815891, 144.958861),
    (-37.816209, 144.961635),
    (-37.810911, 144.96269),
    (-37.815992, 144.961028),
    (-37.819101, 144.954229),
    (-37.813175, 144.952919),
]
USER_XY = [
    (-37.81461946, 144.9744435),
    (-37.81336896, 144.9517447),
    (-37.81820165, 144.9628228),
    (-37.80902401, 144.9655747),
    (-37.82033055, 144.9553119),
    (-37.81207636, 144.9589069),
    (-37.81485342, 144.968247),
    (-37.80881047, 144.9717293),
    (-37.81345699, 144.9636203),
    (-37.81651767, 144.9578495),
    (-37.81662789, 144.9537845),
    (-37.8110894, 144.9687622),
    (-37.81348882, 144.9556612),
    (-37.81983154, 144.9588877),
    (-37.81624798, 144.9714434),
    (-37.81288066, 144.9716184),
    (-37.8107011, 144.9620061),
    (-37.81490372, 144.9606025),
    (-37.81624214, 144.9654078),
    (-37.80818508, 144.9688298),
]


def dist_km(a, b) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) * 111.0


def build_scenario(seed: int = 42) -> dict:
    rng = random.Random(seed)
    # v4：加大规模（评测仍应秒级）
    n_node = 10
    n_ms = 10
    n_aims = 3
    n_req = 24
    n_ai_req = 8

    nodes = []
    xs = [EDGE_XY[i][0] for i in range(n_node)]
    ys = [EDGE_XY[i][1] for i in range(n_node)]
    x_mean = sum(xs) / n_node
    y_mean = sum(ys) / n_node
    for i in range(n_node):
        d = dist_km((x_mean, y_mean), (xs[i], ys[i]))
        # 中心附近给 GPU，保证 AI 服务可放置
        gpu = 5 if d < 0.55 else 0
        if gpu == 0:
            cpu, memory, bw = 22, 280, rng.randint(20, 30)
        else:
            cpu, memory, bw = 36, 560, rng.randint(45, 65)
        nodes.append(
            {
                "id": i,
                "x": xs[i],
                "y": ys[i],
                "cpu": cpu,
                "gpu": gpu,
                "memory": memory,
                "bandwidth": bw,
            }
        )

    services = []
    for i in range(n_ms):
        services.append(
            {
                "id": i,
                "is_ai": False,
                "alpha": float(rng.randint(7, 10)),
                "cpu": 1,
                "gpu": 0,
                "memory": 13,
                "data": 1,
            }
        )
    for i in range(n_aims):
        dnn_num = rng.randint(2, 3)
        dnn_alpha = [rng.randint(20, 30) for _ in range(dnn_num)]
        exe = sum(1.0 / a for a in dnn_alpha)
        alpha = round(1.0 / exe, 4)
        services.append(
            {
                "id": n_ms + i,
                "is_ai": True,
                "alpha": alpha,
                "cpu": 3,
                "gpu": 1,
                "memory": 65,
                "data": 3,
                "dnn_alpha": dnn_alpha,
            }
        )

    graph = [[0] * n_node for _ in range(n_node)]
    for i in range(n_node):
        graph[i][i] = 1
        for j in range(n_node):
            if i != j and dist_km((nodes[i]["x"], nodes[i]["y"]), (nodes[j]["x"], nodes[j]["y"])) < 5:
                graph[i][j] = 1
    for i in range(n_node):
        if sum(graph[i]) <= 1:
            for j in range(n_node):
                graph[i][j] = 1
                graph[j][i] = 1

    requests = []
    for rid in range(n_req):
        ux, uy = USER_XY[rid % len(USER_XY)]
        lamda = round(rng.uniform(2.0, 4.0), 4)
        if rid < n_ai_req:
            n_f = rng.randint(2, 3)
            n_a = rng.randint(1, min(2, n_aims))
            chain_aims = rng.sample(range(n_ms, n_ms + n_aims), n_a)
            chain_ms = rng.sample(range(n_ms), n_f)
            chain = chain_aims + chain_ms
        else:
            n_f = rng.randint(3, 5)
            chain = rng.sample(range(n_ms), n_f)
        entry = min(
            range(n_node),
            key=lambda k: dist_km((ux, uy), (nodes[k]["x"], nodes[k]["y"])),
        )
        requests.append(
            {
                "id": rid,
                "x": ux,
                "y": uy,
                "lamda": lamda,
                "chain": chain,
                "entry_node": entry,
            }
        )

    rates = [0.0] * (n_ms + n_aims)
    for req in requests:
        for sid in req["chain"]:
            rates[sid] += req["lamda"]
    demand = []
    for sid, svc in enumerate(services):
        demand.append(int(math.ceil((rates[sid] + 1.0) / float(svc["alpha"]))))

    node_bw_order = sorted(range(n_node), key=lambda k: nodes[k]["bandwidth"], reverse=True)
    gpu_nodes = [k for k in node_bw_order if nodes[k]["gpu"] > 0] or node_bw_order[:1]
    svc_order = sorted(range(n_ms + n_aims), key=lambda s: rates[s], reverse=True)
    entry_by_svc = [0] * (n_ms + n_aims)
    ai_ids = [s for s in svc_order if services[s]["is_ai"]]
    ms_ids = [s for s in svc_order if not services[s]["is_ai"]]
    for idx, s in enumerate(ai_ids):
        entry_by_svc[s] = gpu_nodes[idx % len(gpu_nodes)]
    edge_nodes = [k for k in node_bw_order if k not in gpu_nodes] or node_bw_order
    for idx, s in enumerate(ms_ids):
        entry_by_svc[s] = edge_nodes[idx % len(edge_nodes)]

    return {
        "seed": seed,
        "nodes": nodes,
        "services": services,
        "requests": requests,
        "graph": graph,
        "demand": demand,
        "entry_node_by_service": entry_by_svc,
        "arrival_rates": rates,
        "sla_delay": 9999.0,
        "sla_load": 9999.0,
    }


def _collect_candidates(scenario: dict) -> list[tuple[list, dict]]:
    """多起点搜索，收集可行候选（已知方案池）。"""
    greedy = preferred_entry_deployment(scenario)
    spread = empty_then_spread(scenario)
    starts = []
    if evaluate(scenario, greedy)["ok"]:
        starts.append(("greedy", greedy))
    if evaluate(scenario, spread)["ok"]:
        starts.append(("spread", spread))
    if not starts:
        raise RuntimeError("no feasible start")

    cands: list[tuple[list, dict]] = []
    for name, st in starts:
        ev0 = evaluate(scenario, st)
        cands.append((st, ev0))
        for seed in (7, 13, 21, 33, 55, 89):
            # 时延优先
            dep = local_search(scenario, st, rounds=2500, seed=seed, mode="delay")
            ev = evaluate(scenario, dep)
            if ev["ok"]:
                cands.append((dep, ev))
            # 负载优先
            dep_l = local_search(scenario, st, rounds=2500, seed=seed + 1, mode="load")
            ev_l = evaluate(scenario, dep_l)
            if ev_l["ok"]:
                cands.append((dep_l, ev_l))
            # 联合
            dep_j = local_search(scenario, st, rounds=2500, seed=seed + 2, mode="joint")
            ev_j = evaluate(scenario, dep_j)
            if ev_j["ok"]:
                cands.append((dep_j, ev_j))
    return cands


def calibrate(scenario: dict) -> dict:
    """
    从候选方案池标定双 SLA：
    - 先找近似最优时延 D*
    - 在 delay <= D* * 1.04 的方案中找最好负载 L*
    - sla_delay ≈ D* * 1.03，sla_load ≈ L* * 1.06（紧但不至于无解）
    """
    cands = _collect_candidates(scenario)
    delay_best = min(cands, key=lambda x: float(x[1]["total_delay"]))
    d_star = float(delay_best[1]["total_delay"])

    near = [
        c
        for c in cands
        if float(c[1]["total_delay"]) <= d_star * 1.04
    ]
    if not near:
        near = [delay_best]
    joint = min(
        near,
        key=lambda x: (float(x[1]["load_balance"]), float(x[1]["total_delay"])),
    )
    # 再从 joint 出发做一轮联合精修
    refined = local_search(scenario, joint[0], rounds=4000, seed=101, mode="joint")
    ref_ev = evaluate(scenario, refined)
    if ref_ev["ok"]:
        joint = (refined, ref_ev)

    good_d = float(joint[1]["total_delay"])
    good_l = float(joint[1]["load_balance"])

    sla_d = round(good_d * 1.03, 4)
    sla_l = round(good_l * 1.06, 6)

    greedy = preferred_entry_deployment(scenario)
    g_ev = evaluate(scenario, greedy)
    # 若朴素解仍双达标，继续收紧到刚好卡死 greedy（优先收紧时延）
    if g_ev["ok"]:
        gd, gl = float(g_ev["total_delay"]), float(g_ev["load_balance"])
        if gd <= sla_d and gl <= sla_l:
            sla_d = round((good_d + gd) / 2.0, 4)
        if gd <= sla_d and gl <= sla_l:
            # 仍过：把负载收到 good 与 greedy 之间偏 good
            sla_l = round(good_l + 0.25 * max(gl - good_l, 0) + 1e-6, 6)
            if gl <= sla_l and gd <= sla_d:
                sla_d = round(good_d * 1.015, 4)

    scenario["sla_delay"] = sla_d
    scenario["sla_load"] = sla_l
    best_ev = evaluate(scenario, joint[0])
    if not best_ev["meets_sla"]:
        # 略放宽仍不可解则报错
        scenario["sla_delay"] = round(good_d * 1.05, 4)
        scenario["sla_load"] = round(good_l * 1.10, 6)
        best_ev = evaluate(scenario, joint[0])
    if not best_ev["meets_sla"]:
        raise RuntimeError(f"calibrated oracle still fails SLA: {best_ev}")

    spread = empty_then_spread(scenario)
    s_ev = evaluate(scenario, spread)
    return {
        "scenario": scenario,
        "greedy": evaluate(scenario, greedy) if g_ev["ok"] else g_ev,
        "spread": evaluate(scenario, spread) if s_ev["ok"] else s_ev,
        "improved": best_ev,
        "improved_deployment": joint[0],
        "sla": scenario["sla_delay"],
        "sla_load": scenario["sla_load"],
        "d_star": d_star,
        "good_d": good_d,
        "good_l": good_l,
    }


def main() -> None:
    scenario = build_scenario(42)
    result = calibrate(scenario)
    scenario = result["scenario"]
    out = TASK_ENV / "scenario.json"
    out.write_text(json.dumps(scenario, indent=2), encoding="utf-8")
    print("wrote", out)
    print(
        "scale nodes",
        len(scenario["nodes"]),
        "req",
        len(scenario["requests"]),
        "svc",
        len(scenario["services"]),
    )
    print("sla_delay", result["sla"], "sla_load", result["sla_load"])
    print("anchor delay/load", result["good_d"], result["good_l"], "d_star", result["d_star"])
    print("greedy meets", result["greedy"].get("meets_sla"), result["greedy"])
    print("improved meets", result["improved"].get("meets_sla"), result["improved"])


if __name__ == "__main__":
    main()
