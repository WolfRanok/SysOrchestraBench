"""Independently recompute mapped SAQ outputs from frozen task inputs."""

import json
import math
from pathlib import Path
import sys


def timed(s):
    """Price transmission, compute, and contention or wait for offload options."""
    totals = {}
    for node, x in s["nodes"].items():
        share = x.get("concurrent", 1)
        totals[node] = share * (s["data"] / x["bandwidth"] + s["work"] / x["speed"]) + x.get("wait", 0)
    return {"totals": totals, "selected": min(totals, key=totals.get)}


def chain(s):
    """Add each serial stage and each non-co-located handoff."""
    totals = {}
    for name, hosts in s["plans"].items():
        steps = sum(s["duration"][str(i)][host] for i, host in enumerate(hosts))
        moves = sum(s["link"][f"{a}-{b}"] for a, b in zip(hosts, hosts[1:]) if a != b)
        totals[name] = steps + moves
    if "deadline" in s:
        return {"totals": totals, "feasible": [k for k in totals if totals[k] <= s["deadline"]]}
    return {"totals": totals, "selected": min(totals, key=totals.get)}


def chain_work(s):
    """Compute chain-stage duration and handoffs from work and bandwidth."""
    durations = {str(i): {host: work / speed for host, speed in s["speed"].items()}
                 for i, work in enumerate(s["work"])}
    totals = {}
    for name, hosts in s["plans"].items():
        compute = sum(durations[str(i)][host] for i, host in enumerate(hosts))
        transfer = sum(s["data"][i] / s["bandwidth"] for i, (a, b) in enumerate(zip(hosts, hosts[1:])) if a != b)
        totals[name] = compute + transfer
    return {"totals": totals, "selected": min(totals, key=totals.get)}


def mm1_chain(s):
    """Combine stationary sojourn times and serial transfer."""
    return {"seconds": sum(1 / (rate - s["load"]) for rate in s["rates"]) + s["data"] / s["bandwidth"]}


def dag(s):
    """Apply predicted resource ceilings, then the parallel completion boundary."""
    results = {}
    for name, nodes in s["plans"].items():
        used = {node: 0 for node in s["resources"]}
        branches = []
        for branch, node in zip(s["branches"], nodes):
            used[node] += branch["units"]
            branches.append(branch["work"] / s["speed"][node] + branch["data"] / s["bandwidth"][node])
        results[name] = (s["root_work"] / s["root_speed"] + max(branches)
                         if all(v <= s["resources"][k] for k, v in used.items()) else None)
    eligible = [k for k, value in results.items() if value is not None]
    return {"totals": results, "selected": min(eligible, key=results.get)}


def video(s):
    """Compute load-weighted M/M/1 delays and background-inclusive server power."""
    plans = {}
    for name, plan in s["plans"].items():
        origin = plan["origin"]
        used = dict.fromkeys(s["background"], 0)
        used[origin] = s["cpu"][0]
        delay = 1 / (s["rates"][0] - s["load"])
        for node, fraction in plan["split"].items():
            used[node] += s["cpu"][1]
            transfer = 0 if node == origin else s["data"] / s["bandwidth"][f"{origin}-{node}"]
            delay += fraction * (1 / (s["rates"][1] - s["load"] * fraction) + transfer)
        power = sum(s["idle"] + (base + used[node] / s["node_cpu"]) * (s["busy"] - s["idle"])
                    for node, base in s["background"].items())
        plans[name] = {"delay_s": delay, "power_w": power, "feasible": power <= s["limit_w"]}
    eligible = [k for k, value in plans.items() if value["feasible"]]
    return {"plans": plans, "selected": min(eligible, key=lambda k: plans[k]["delay_s"], default=None)}


def score(s):
    """Normalize deployment telemetry before weighting."""
    totals = {k: sum(weight * value / base for weight, value, base in
                     zip(s["weights"], [row[0] / s["seconds"], *row[1:]], s["baseline"]))
              for k, row in s["plans"].items()}
    return {"totals": totals, "selected": min(totals, key=totals.get)}


def policy(s):
    """Select minimum network payload among eligible failure-rate policies."""
    plans = {key: {"failure_pct": 100 * f / (n + f), "payload_gbit": d / 1000}
             for key, (n, f, d) in s["plans"].items()}
    eligible = [k for k, x in plans.items() if x["failure_pct"] <= s["limit_pct"]]
    return {"plans": plans, "selected": min(eligible, key=lambda k: plans[k]["payload_gbit"])}


def reward(s):
    """Compute per-service weighted performance and utilization rewards."""
    totals = {key: sum(a * 1000 / delay - b * use
                       for (a, b), (delay, use) in zip(s["weights"], rows))
              for key, rows in s["plans"].items()}
    return {"totals": totals, "selected": max(totals, key=totals.get)}


def scaling(s):
    """Calculate load-induced response delay and trigger scaling only above the SLO."""
    intensity = s["current"] / (s["instances"] * s["rate"])
    delay = s["fixed_ms"] + (1000 / s["rate"]) / (1 - intensity)
    added = math.ceil((s["current"] - s["previous"]) * s["instances"] / s["previous"])
    return {"delay_ms": delay, "add": added if delay > s["limit_ms"] else 0}


def near_gateway(s):
    """Apply fit-constrained greedy placement and debit memory at each step."""
    free = dict(s["memory"])
    parent = None
    selected = {}
    for name, need in s["services"].items():
        distances = ({n: sum(values) / len(values) for n, values in s["gateways"].items()}
                     if parent is None else s["links"][parent])
        parent = min((n for n in distances if free[n] >= need), key=distances.get)
        selected[name] = parent
        free[parent] -= need
    return {"placement": selected}


def cluster(s):
    """Filter by capacity and latency before ranking remaining CPU."""
    cpu, ram = (s["replicas"] * x for x in s["per_replica"])
    feasible = [k for k, (c, r, latency) in s["nodes"].items()
                if c >= cpu and r >= ram and latency <= s["limit_ms"]]
    return {"feasible": feasible, "selected": max(feasible, key=lambda k: s["nodes"][k][0] - cpu)}


def occupancy(s):
    """Check post-deployment capacity and occupancy for both resources."""
    return {"feasible": [k for k, (capacity, used) in s["nodes"].items()
                         if all(u + add <= cap and (u + add) / cap <= s["limit"]
                                for cap, u, add in zip(capacity, used, s["request"]))]}


def energy(s):
    """Compute idle and frequency-scaled dynamic power for a fixed workload."""
    watts = {k: idle + beta * (s["instances"] / cores) * freq**2
             for k, (cores, freq, beta, idle) in s["nodes"].items()}
    return {"totals": watts, "selected": min(watts, key=watts.get)}


def partition(s):
    """Classify weighted call edges under each proposed partition."""
    plans = {}
    for name, groups in s["plans"].items():
        membership = {service: i for i, group in enumerate(groups) for service in group}
        inside = sum(w for a, b, w in s["edges"] if membership[a] == membership[b])
        plans[name] = {"internal": inside, "external": sum(w for a, b, w in s["edges"]) - inside}
    return {"plans": plans, "selected": max(plans, key=lambda k: plans[k]["internal"])}


def offload(s):
    """Compare a stable M/M/1 transfer path with local work."""
    rho = s["load"] * s["processing_ms"] / 1000
    totals = {"local": s["local_ms"], "edge": s["network_ms"] + s["processing_ms"] / (1 - rho)}
    return {"totals": totals, "selected": min(totals, key=totals.get)}


def q_update(s):
    """Compute the Bellman update with the maximum successor-state value."""
    return {"value": s["old"] + s["alpha"] * (s["reward"] + s["gamma"] * s["next_max"] - s["old"])}


def slo(s):
    """Apply the exponential SLO penalty only above the threshold."""
    excess = max(0, (s["latency"] - s["limit"]) / s["limit"])
    return {"value": math.exp(-excess**2)}


def stability(s):
    """Find the smallest integer CPU allocation satisfying strict stability."""
    return {"cores": s["arrivals"] // s["per_core"] + 1}


def transfer(s):
    """Price communication with the bandwidth of the placement scope."""
    totals = {k: s["data"] / s["bandwidth"][scope] for k, scope in s["plans"].items()}
    return {"totals": totals, "selected": min(totals, key=totals.get)}


AUDITS = {function.__name__: function for function in (
    timed, chain, chain_work, mm1_chain, dag, video, score, policy, reward, scaling,
    near_gateway, cluster, occupancy, energy, partition, offload, q_update, slo, stability, transfer,
)}


def unique_object(pairs):
    """Reject duplicate object keys."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def compare(actual, expected, path="audit"):
    """Compare JSON; allow 0.001 absolute error on real-valued results."""
    if type(expected) is float:
        if type(actual) not in (int, float) or not math.isclose(actual, expected, abs_tol=0.001, rel_tol=0):
            raise ValueError(f"{path}: incorrect numerical value")
        return
    if type(actual) is not type(expected):
        raise ValueError(f"{path}: incorrect type")
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise ValueError(f"{path}: incorrect fields")
        for key, value in expected.items():
            compare(actual[key], value, f"{path}.{key}")
    elif actual != expected:
        raise ValueError(f"{path}: incorrect value")


def main():
    """Validate against the verifier's private frozen scenario."""
    scenario_path, report_path = map(Path, sys.argv[1:])
    scenario = json.loads(scenario_path.read_text(encoding="utf-8"))
    expected = AUDITS[scenario["kind"]](scenario)
    try:
        report = json.loads(report_path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        compare(report, expected)
    except (OSError, ValueError) as error:
        print(f"Audit rejected: {error}", file=sys.stderr)
        return 1
    print("Audit accepted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
