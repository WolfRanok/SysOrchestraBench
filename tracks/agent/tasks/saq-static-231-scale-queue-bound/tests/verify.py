"""Recompute advanced SAQ deployment and routing audits from frozen inputs."""

import json
import math
from pathlib import Path
import sys


def decision(totals, max_score=False):
    """Return every computed score and its optimal candidate."""
    rank = max if max_score else min
    return {"totals": totals, "selected": rank(totals, key=totals.get)}


def ledger(s):
    """Weight downstream delay by replica counts, then minimize eligible cost."""
    records = {}
    for key, rows in s["plans"].items():
        n = sum(row[0] for row in rows)
        records[key] = {"delay": s["prefix"] + s["link"] + sum(c*d for c,d,_ in rows)/n,
                        "cost": sum(c*p for c,_,p in rows)}
    eligible = [k for k, r in records.items() if r["delay"] <= s["limit"]]
    return {"plans": records, "selected": min(eligible, key=lambda k: records[k]["cost"])}


def update(s):
    """Compare SLO-adjusted rewards across two observed states."""
    values = [math.exp(-max(0, (rt-limit)/limit)**2)/util for rt,limit,util in s["states"]]
    return {"before": values[0], "after": values[1], "improved": values[1] > values[0]}


def mobile(s):
    """Compare weighted latency and device energy under a hard deadline."""
    records = {}
    for k, (freq, rate, power) in s["options"].items():
        tx = s["data"]/rate if rate else 0
        compute = s["work"]/freq
        delay = tx + compute
        energy = power * (tx if rate else compute)
        records[k] = {"delay": delay, "energy": energy,
                      "score": s["weights"][0]*delay + s["weights"][1]*energy}
    eligible = [k for k, r in records.items() if r["delay"] <= s["deadline"]]
    return {"plans": records, "selected": min(eligible, key=lambda k: records[k]["score"])}


def dvfs(s):
    """Compute per-config DVFS response delay and power."""
    records = {}
    for key, frequencies in s["plans"].items():
        delay = s["link_ms"]
        watts = 0
        for f, (n, cores, base, beta, idle) in zip(frequencies,s["servers"]):
            util = n/cores
            rate = base*(f*util + 1-util)
            rho = s["arrival"]/(n*rate)
            delay += 1000/(rate*(1-rho))
            watts += beta*util*f*f+idle
        records[key] = {"delay_ms":delay,"watts":watts}
    eligible = [k for k,r in records.items() if r["delay_ms"] <= s["limit"]]
    return {"plans":records,"selected":min(eligible,key=lambda k:records[k]["watts"])}


def cores(s):
    """Enumerate all stable positive full allocations."""
    totals = {}
    for a in range(1,s["total"]):
        cap = [a*s["per_core"], (s["total"]-a)*s["per_core"]]
        gaps = [c-r for c,r in zip(cap,s["arrival"])]
        if min(gaps)>0:
            totals[str(a)] = sum(r/gap for r,gap in zip(s["arrival"],gaps))
    return decision(totals)


def balance(s):
    """Measure rewards using the post-action population Gini coefficient."""
    totals = {}
    for k, allocation in s["plans"].items():
        n = sum(allocation)
        cost = sum(a*b for a,b in zip(allocation,s["cost"])) / n/s["cost_max"]
        delay = sum(a*b for a,b in zip(allocation,s["delay"])) / n/s["delay_max"]
        post = [a+b for a,b in zip(allocation,s["existing"])]
        gini = sum(abs(a-b) for a in post for b in post)/(2*len(post)*sum(post))
        totals[k] = sum(w*(1-x) for w,x in zip(s["weights"],[cost,delay,gini]))
    return decision(totals, max_score=True)


def desired(s):
    """Round each resource replica target and apply the inactivity penalty."""
    per_resource = [math.ceil(u/(s["target"]*r)) for u,r in zip(s["usage"],s["request"])]
    target = math.ceil(sum(a*b for a,b in zip(per_resource,s["weights"])))
    reward = 1 if target == s["replicas"] else -s["counter"] if s["counter"] > 2 else 0
    return {"desired":target,"reward":reward}


def action(s):
    """Compare normalized latency, normalized count and change penalty."""
    totals = {}
    for k,(latency,count,changed) in s["plans"].items():
        metrics = [1-latency/s["latency_max"],1-count/s["count_max"],-1 if changed else 1]
        totals[k] = sum(a*b for a,b in zip(s["weights"],metrics))
    return decision(totals,max_score=True)


def linear(s):
    """Compare separate service weighting in a linear reward."""
    totals = {k:sum(-a*rt+b*u for (a,b),(rt,u) in zip(s["weights"],rows))
              for k,rows in s["plans"].items()}
    return decision(totals,max_score=True)


def weighted(s):
    """Weight the execution approximation by traffic distribution."""
    totals = {}
    for k, rows in s["plans"].items():
        total = sum(row[1] for row in rows)
        totals[k] = sum(load/(rate*(1-load/(n*rate))) for (n,load),rate in zip(rows,s["rates"]))/total
    return decision(totals)


def node_score(s):
    """Apply signed, normalized node evaluation terms."""
    return decision({k:sum(w*x/b for w,x,b in zip(s["weights"],row,s["baselines"]))
                     for k,row in s["candidates"].items()}, max_score=True)


def serial_queue(s):
    """Sum fixed chain-stage sojourns and inter-node latency."""
    base = sum(1000/(c*mu-s["arrival"]) for c,mu in s["stages"])
    return decision({k:base + s["hop_ms"]*sum(a!=b for a,b in zip(nodes,nodes[1:]))
                     for k,nodes in s["plans"].items()})


def split_queue(s):
    """Compute the traffic-weighted delay over second-stage branches."""
    base = 1000/(s["first_cores"]*s["rate"]-s["arrival"])
    return decision({k:base + sum(load/s["arrival"]*(1000/(n*s["rate"]-load)+hop)
                                  for (n,load,hop) in rows) for k,rows in s["plans"].items()})


def consolidate(s):
    """Compare the utilization and cost of active hosts."""
    plans = {}
    for k,alloc in s["plans"].items():
        active = [(n,cost) for n,cost in zip(alloc,s["fixed"]) if n]
        plans[k] = {"utilization":sum(alloc)/(len(active)*s["capacity"]),
                    "cost":sum(cost+n*s["variable"] for n,cost in active)}
    return {"plans":plans,"selected":min(plans,key=lambda k:plans[k]["cost"])}


def increase(s):
    """Compute the intensity factor and the stated theorem's bound."""
    before = s["arrival"]/(s["replicas"]*s["rate"])
    after = before/s["factor"]
    return {"before":before,"after":after,"a4":((1-before)/(1-after))**2,
            "bound_ms":s["previous_ms"]/s["factor"]}


def budget(s):
    """Allocate chain budgets and take the tightest per-service delay."""
    results = {}
    for service,rate in s["rates"].items():
        relevant = [row for row in s["chains"] if service in row["services"]]
        dmin = min(row["deadline"]*rate/sum(s["rates"][n] for n in row["services"]) for row in relevant)
        arrival = sum(row["arrival"] for row in relevant)
        bound = arrival/(rate-1/(dmin*s["beta"]))
        results[service] = {"dmin":dmin,"instances":math.floor(bound)+1}
    return {"services":results}


def pora(s):
    """Blend normalized reciprocal-delay and core probabilities."""
    inverse = {k:1/v[0] for k,v in s["nodes"].items()}
    core_sum = sum(v[1] for v in s["nodes"].values())
    probs = {k:s["alpha"]*inverse[k]/sum(inverse.values())+(1-s["alpha"])*v[1]/core_sum
             for k,v in s["nodes"].items()}
    if "target" in s:
        return {"probability":probs[s["target"]]}
    return {"probabilities":probs,"selected":max(probs,key=probs.get)}


def migration(s):
    """Apply the migration revenue gate after charging all migration cost."""
    cost = s["instances"]*sum(s["unit_costs"])
    surplus = (s["before"]-s["after"])/(cost*s["probability"])-s["increment"]
    return {"cost":cost,"revenue":surplus,"migrate":surplus>0}


AUDITS = {fn.__name__:fn for fn in (ledger,update,mobile,dvfs,cores,balance,desired,action,linear,
          weighted,node_score,serial_queue,split_queue,consolidate,increase,budget,pora,migration)}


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
