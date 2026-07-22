# 边缘微服务部署时延核：从 NEW_PPO Environment 抽离，无 torch，确定性评测用。
# 部署矩阵 + 固定场景 → 资源可行性 + 总时延（接入/逗留/通信/回传）。

from __future__ import annotations

import base64
import json
import math
from copy import deepcopy
from pathlib import Path
from typing import Any


def factorial(n: int) -> int:
    if n <= 1:
        return 1
    k = 1
    for i in range(2, n + 1):
        k *= i
    return k


def load_scenario(scenario: dict[str, Any]) -> dict[str, Any]:
    """浅校验并返回场景副本。"""
    required = (
        "nodes",
        "services",
        "requests",
        "graph",
        "demand",
        "entry_node_by_service",
        "sla_delay",
    )
    for key in required:
        if key not in scenario:
            raise ValueError(f"scenario missing key: {key}")
    return deepcopy(scenario)


def validate_deployment(scenario: dict[str, Any], deployment: list[list[int]]) -> list[str]:
    """检查部署矩阵形状、实例总数、CPU/GPU/内存是否超容量。"""
    errors: list[str] = []
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])
    if len(deployment) != n_svc:
        errors.append(f"deployment rows={len(deployment)} expected {n_svc}")
        return errors
    for s, row in enumerate(deployment):
        if len(row) != n_node:
            errors.append(f"deployment[{s}] cols={len(row)} expected {n_node}")
            return errors
        if any((not isinstance(v, int)) or v < 0 for v in row):
            errors.append(f"deployment[{s}] has non-integer or negative counts")
        total = sum(row)
        need = int(scenario["demand"][s])
        if total != need:
            errors.append(
                f"service {s}: total instances={total}, required demand={need}"
            )

    cpu_left = [int(n["cpu"]) for n in scenario["nodes"]]
    gpu_left = [int(n["gpu"]) for n in scenario["nodes"]]
    mem_left = [int(n["memory"]) for n in scenario["nodes"]]
    for s, svc in enumerate(scenario["services"]):
        for k in range(n_node):
            cnt = int(deployment[s][k])
            if cnt == 0:
                continue
            cpu_left[k] -= cnt * int(svc["cpu"])
            gpu_left[k] -= cnt * int(svc["gpu"])
            mem_left[k] -= cnt * int(svc["memory"])
    for k, node in enumerate(scenario["nodes"]):
        if cpu_left[k] < 0:
            errors.append(f"node {node['id']}: CPU overflow remaining={cpu_left[k]}")
        if gpu_left[k] < 0:
            errors.append(f"node {node['id']}: GPU overflow remaining={gpu_left[k]}")
        if mem_left[k] < 0:
            errors.append(f"node {node['id']}: memory overflow remaining={mem_left[k]}")
    return errors


def _ms_nodes(deployment: list[list[int]], sid: int, nodes: list[dict]) -> list[int]:
    return [n["id"] for n in nodes if deployment[sid][n["id"]] > 0]


def _optimize_rout_nodes(
    graph: list[list[int]],
    request: list[int],
    ms_node_dict: dict[int, list[int]],
) -> dict[int, list[int]]:
    """双向可达剪枝，对齐 NEW_PPO.optimize_rout_node。"""
    result = {k: list(v) for k, v in ms_node_dict.items()}
    first = request[0]
    for ms in request[1:]:
        node1 = result[first]
        node2 = result[ms]
        if not node1:
            result[ms] = []
        else:
            lag = {j: 0 for j in node2}
            for i in node1:
                for j in node2:
                    if graph[i][j] != 0:
                        lag[j] += 1
            result[ms] = [j for j in node2 if lag[j] > 0]
        first = ms

    sur = request[-1]
    for ms in reversed(request):
        if ms == sur:
            continue
        node1 = result[sur]
        node2 = result[ms]
        if node1:
            lag = {j: 0 for j in node2}
            for i in node1:
                for j in node2:
                    if graph[i][j] != 0:
                        lag[j] += 1
            result[ms] = [j for j in node2 if lag[j] > 0]
        sur = ms
    return result


def _forward_prob(deployment: list[list[int]], sid: int, node_id: int, cand: list[int]) -> float:
    total = sum(deployment[sid][j] for j in cand)
    if total <= 0:
        return 0.0
    return round(deployment[sid][node_id] / total, 3)


def build_routes(
    scenario: dict[str, Any], deployment: list[list[int]]
) -> dict[int, list[list[tuple[int, int, int, float]]]]:
    """
    每条请求的路由邻接表。
    元组: (prev_node, cur_node, service_id, prob)；首跳 prev_node=-1。
    """
    graph = scenario["graph"]
    nodes = scenario["nodes"]
    routes: dict[int, list[list[tuple[int, int, int, float]]]] = {}
    for req in scenario["requests"]:
        rid = int(req["id"])
        chain = [int(x) for x in req["chain"]]
        entry = int(req["entry_node"])
        ms_node_dict: dict[int, list[int]] = {chain[0]: [entry]}
        for sid in chain[1:]:
            ms_node_dict[sid] = _ms_nodes(deployment, sid, nodes)
        ms_node_dict = _optimize_rout_nodes(graph, chain, ms_node_dict)

        path: list[list[tuple[int, int, int, float]]] = []
        pre = list(ms_node_dict[chain[0]])
        path.append([(-1, pre[0], chain[0], 1.0)])
        for sid in chain[1:]:
            all_nodes = list(ms_node_dict[sid])
            hop: list[tuple[int, int, int, float]] = []
            for node in pre:
                reachable = [j for j in all_nodes if graph[node][j] != 0]
                for j in reachable:
                    p = _forward_prob(deployment, sid, j, reachable)
                    hop.append((node, j, sid, p))
            pre = all_nodes
            path.append(hop)
        routes[rid] = path
    return routes


def traffic_distribution(
    scenario: dict[str, Any],
    routes: dict[int, list[list[tuple[int, int, int, float]]]],
) -> list[list[float]]:
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])
    mtd = [[0.0 for _ in range(n_node)] for _ in range(n_svc)]
    for req in scenario["requests"]:
        rid = int(req["id"])
        chain = [int(x) for x in req["chain"]]
        lamda = float(req["lamda"])
        rout = routes[rid]
        traffic: dict[int, float] = {}
        for idx, hops in enumerate(rout):
            new_traffic: dict[int, float] = {}
            sid = chain[idx]
            for last_node, this_node, _, p in hops:
                if last_node == -1:
                    mtd[sid][this_node] += lamda * p
                    traffic[this_node] = traffic.get(this_node, 0.0) + lamda * p
                else:
                    mtd[sid][this_node] += traffic[last_node] * p
                    new_traffic[this_node] = new_traffic.get(this_node, 0.0) + traffic[last_node] * p
            if idx > 0:
                traffic = new_traffic
    return mtd


def sojourn_delay(
    scenario: dict[str, Any],
    deployment: list[list[int]],
    traffic: list[list[float]],
) -> float:
    total = 0.0
    n_svc = len(scenario["services"])
    n_node = len(scenario["nodes"])
    for sid in range(n_svc):
        svc = scenario["services"][sid]
        alpha = float(svc["alpha"])
        is_ai = bool(svc["is_ai"])
        for kid in range(n_node):
            lamda = traffic[sid][kid]
            if lamda == 0:
                continue
            num = int(deployment[sid][kid])
            if num == 0:
                continue
            rh0 = lamda / alpha
            rh1 = lamda / (num * alpha)
            if 0.0 < rh1 < 0.99:
                v1 = 0.0
                for n in range(num):
                    v1 += (rh0**n) / factorial(n)
                v5 = factorial(num)
                p0 = (v1 + (rh0**num) / (v5 * (1 - rh1))) ** -1
                delay = 1.0 / alpha + rh1 * (rh0**num) * p0 / (lamda * v5 * ((1 - rh1) ** 2))
            else:
                delay = 10.0 if is_ai else 5.0
            total += delay
    return total


def access_delay(scenario: dict[str, Any]) -> float:
    total = 0.0
    nodes = scenario["nodes"]
    services = scenario["services"]
    for req in scenario["requests"]:
        entry = int(req["entry_node"])
        sid0 = int(req["chain"][0])
        data = float(services[sid0]["data"])
        bw = float(nodes[entry]["bandwidth"])
        total += data / bw * float(req["lamda"])
    return total


def communication_delay(
    scenario: dict[str, Any],
    routes: dict[int, list[list[tuple[int, int, int, float]]]],
) -> float:
    total = 0.0
    nodes = scenario["nodes"]
    services = scenario["services"]
    for req in scenario["requests"]:
        rid = int(req["id"])
        chain = [int(x) for x in req["chain"]]
        rout = routes[rid]
        lamda_of_node = {int(req["entry_node"]): float(req["lamda"])}
        user_comm = 0.0
        for idx in range(1, len(rout)):
            hops = rout[idx]
            if not hops:
                user_comm += 5.0
                continue
            new_lamda: dict[int, float] = {}
            for pre, cur, _, p in hops:
                ms = services[chain[idx - 1]]
                ms_lamda = lamda_of_node[pre] * p
                new_lamda[cur] = new_lamda.get(cur, 0.0) + ms_lamda
                if pre != cur:
                    bw = float(nodes[cur]["bandwidth"])
                    user_comm += float(ms["data"]) / bw * ms_lamda
            lamda_of_node = new_lamda
        total += user_comm
    return total


def return_delay(
    scenario: dict[str, Any],
    routes: dict[int, list[list[tuple[int, int, int, float]]]],
) -> float:
    total = 0.0
    nodes = scenario["nodes"]
    services = scenario["services"]
    for req in scenario["requests"]:
        rid = int(req["id"])
        chain = [int(x) for x in req["chain"]]
        rout = routes[rid]
        lamda = float(req["lamda"])
        lamda_of_node: dict[int, float] = {}
        for idx, hops in enumerate(rout):
            if idx == 0:
                for _, node, _, p in hops:
                    lamda_of_node[node] = lamda * p
            else:
                new_lamda: dict[int, float] = {}
                for pre, node, _, p in hops:
                    ms_lamda = lamda_of_node[pre] * p
                    new_lamda[node] = new_lamda.get(node, 0.0) + ms_lamda
                lamda_of_node = new_lamda
        last = services[chain[-1]]
        for kid, value in lamda_of_node.items():
            bw = float(nodes[kid]["bandwidth"])
            total += float(last["data"]) / bw * value
    return total


def cal_load_balance(scenario: dict[str, Any], deployment: list[list[int]]) -> float:
    """CPU/GPU/内存利用率方差之和（越小越均衡）。"""
    n_node = len(scenario["nodes"])
    cpu_cap = [float(n["cpu"]) for n in scenario["nodes"]]
    gpu_cap = [float(n["gpu"]) for n in scenario["nodes"]]
    mem_cap = [float(n["memory"]) for n in scenario["nodes"]]
    cpu_used = [0.0] * n_node
    gpu_used = [0.0] * n_node
    mem_used = [0.0] * n_node
    for s, svc in enumerate(scenario["services"]):
        for k in range(n_node):
            cnt = int(deployment[s][k])
            cpu_used[k] += cnt * float(svc["cpu"])
            gpu_used[k] += cnt * float(svc["gpu"])
            mem_used[k] += cnt * float(svc["memory"])
    u_cpu = [cpu_used[k] / cpu_cap[k] for k in range(n_node)]
    u_mem = [mem_used[k] / mem_cap[k] for k in range(n_node)]
    u_gpu = []
    for k in range(n_node):
        if gpu_cap[k] > 0:
            u_gpu.append(gpu_used[k] / gpu_cap[k])
        else:
            u_gpu.append(0.0)
    def _var(xs: list[float]) -> float:
        m = sum(xs) / len(xs)
        return sum((x - m) ** 2 for x in xs) / len(xs)
    return _var(u_cpu) + _var(u_gpu) + _var(u_mem)


def evaluate(scenario: dict[str, Any], deployment: list[list[int]]) -> dict[str, Any]:
    """主入口：返回可行性、分项时延、负载与是否满足 SLA。"""
    errors = validate_deployment(scenario, deployment)
    if errors:
        return {
            "ok": False,
            "errors": errors,
            "total_delay": None,
            "load_balance": None,
            "meets_sla": False,
        }
    routes = build_routes(scenario, deployment)
    traffic = traffic_distribution(scenario, routes)
    acc = access_delay(scenario)
    soj = sojourn_delay(scenario, deployment, traffic)
    comm = communication_delay(scenario, routes)
    ret = return_delay(scenario, routes)
    total = acc + soj + comm + ret
    load = cal_load_balance(scenario, deployment)
    sla = float(scenario["sla_delay"])
    sla_load = float(scenario.get("sla_load", 1e9))
    meets = (total <= sla) and (load <= sla_load)
    return {
        "ok": True,
        "errors": [],
        "total_delay": total,
        "access_delay": acc,
        "sojourn_delay": soj,
        "communication_delay": comm,
        "return_delay": ret,
        "load_balance": load,
        "meets_sla": meets,
        "sla_delay": sla,
        "sla_load": sla_load,
    }


def unlock_stage2(app_dir: str | Path = "/app") -> Path | None:
    """
    Stage1 通过后才把 stage2 场景写到磁盘。
    载荷来自编译进镜像的 stage2_payload（无求解答案，只是第二份工作负载）。
    """
    app = Path(app_dir)
    out = app / "scenario_stage2.json"
    if out.exists():
        return out
    try:
        from stage2_payload import STAGE2_B64  # type: ignore
    except Exception:
        return None
    raw = base64.b64decode(STAGE2_B64.encode("ascii"))
    out.write_text(raw.decode("utf-8"), encoding="utf-8")
    try:
        out.chmod(0o444)
    except OSError:
        pass
    return out
