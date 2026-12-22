"""Recompute the fourth SAQ batch from frozen operational inputs."""

from collections import Counter
from itertools import product
import json
import math
from pathlib import Path
from statistics import pvariance
import sys


def ranked(totals, best=min):
    """Select the best candidate from complete numeric results."""
    return {"totals": totals, "selected": best(totals, key=totals.get)}


def offload(s):
    """Combine input transmission and remote computation."""
    return ranked({k:s["data"]/bandwidth+s["work"]/speed for k,(bandwidth,speed) in s["nodes"].items()})


def latcost(s):
    """Average the two normalized rewards for single-cluster placement."""
    return ranked({k:sum(1-v/limit for v,limit in zip(row,s["normalizers"]))/2
                   for k,row in s["nodes"].items()}, max)


def penalty(s):
    """Evaluate the final latency and consecutive inactive actions."""
    counter = 0
    for latency, inactive in s["steps"]:
        counter = counter + 1 if inactive else 0
    limit = s["limit"]
    reward = -latency if latency <= limit else -limit * (counter if counter>2 else 1)
    return {"reward":reward}


def path(s):
    """Calculate full path duration and deadline eligibility."""
    totals = {k:sum(w/speed for w,speed in zip(s["work"],speeds)) + propagation
                + s["payload"]/bandwidth + sum(s["endpoints"])
              for k,(speeds, propagation, bandwidth) in s["paths"].items()}
    return {"totals":totals,"feasible":[k for k,v in totals.items() if v<=s["deadline"]]}


def rewards(s):
    """Compare the before and after linear service rewards."""
    before, after = [-s["weights"][0]*latency+s["weights"][1]*use for latency,use in s["states"]]
    return {"before":before,"after":after,"improved":after>before}


def variance(s):
    """Accumulate allocations into node occupancies and take population variance."""
    resources = []
    for index, cap in enumerate(s["capacity"]):
        usage = dict.fromkeys(s["nodes"], 0.0)
        for node, *amounts in s["containers"]:
            usage[node] += amounts[index]/cap
        resources.append(pvariance(usage.values()))
    return {"weighted":sum(w*v for w,v in zip(s["weights"],resources))}


def colocation(s):
    """Check node capacity, then charge only inter-node transmission."""
    totals = {}
    for name, nodes in s["plans"].items():
        cpu = Counter()
        for node, need in zip(nodes,s["requirements"]):
            cpu[node] += need
        if any(amount > s["capacity"][node] for node,amount in cpu.items()):
            totals[name] = None
        else:
            transfer = (1000*8*s["data_mb"]/s["bandwidth"] if nodes[0]!=nodes[1] else 0)
            totals[name] = float(sum(s["stage_ms"])+transfer)
    possible = {k:v for k,v in totals.items() if v is not None}
    return {"totals":totals,"selected":min(possible,key=possible.get)}


def status(s):
    """Apply the strict service intensity gate to all observed loads."""
    return {"states":{k:{"rho":arrival/(s["units"]*s["rate"]),
                          "stable":arrival < s["units"]*s["rate"]}
                      for k,arrival in s["arrivals"].items()}}


def packing(s):
    """Subtract the fixed database footprint before finding the tightest bound."""
    return {"instances":min(math.floor((total-fixed)/per) for total,fixed,per in
                            zip(s["capacity"],s["fixed"],s["per"]))}


def option_queue(s):
    """Check core and stability limits before comparing response delay."""
    plans = {}
    for k,units in s["plans"].items():
        slack = units*s["rate"]-s["load"]
        feasible = slack>0 and units<=s["max_cores"]
        plans[k] = {"stable":slack>0,"delay_ms":1000/slack if feasible else None}
    valid = [k for k,r in plans.items() if r["delay_ms"] is not None]
    return {"plans":plans,"selected":min(valid,key=lambda k:plans[k]["delay_ms"])}


def delay_size(s):
    """Enforce the strictly greater instance inequality."""
    totals = {k:math.floor(s["load"]/(rate-1/(s["seconds"]*s["beta"])))+1
              for k,rate in s["rates"].items()}
    return ranked(totals)


def one_queue(s):
    """Add processing and queue delay for a stable single-server model."""
    capacity = s["units"]*s["per_core"]
    return {"delay_ms":1000/(capacity-s["load"])}


def resources(s):
    """Check aggregate demand of two different microservice types."""
    usage = [sum(count*row[j] for count,row in zip(s["counts"],s["per"])) for j in range(len(s["capacity"]))]
    return {"usage":usage,"feasible":all(a<=b for a,b in zip(usage,s["capacity"]))}


def fixed_chain(s):
    """Charge only directed hops traversed by the fixed route."""
    total = sum(s["processing"]) + sum(s["link"][f"{a}-{b}"] for a,b in zip(s["route"],s["route"][1:]))
    return {"total_ms":total,"meets":total<=s["limit"]}


def allocate(s):
    """Find strict minimum and verify host fit."""
    required = s["load"]//s["rate"]+1
    return {"required":required,"feasible":[k for k,cap in s["hosts"].items() if required<=cap]}


def symmetry(s):
    """Use the stated initialization expression before power-of-two rounding."""
    return {"initial":2**math.ceil(math.log2(s["load"]/s["rate"]+1))}


def roundtrip(s):
    """Compute complete round-trip cloud and edge waiting times."""
    return ranked({k:s["compute_ms"]+2*(1000*s["data_mb"]/rate+prop)
                   for k,(rate,prop) in s["options"].items()})


def full_placement(s):
    """Enumerate placements, applying host CPU limits and communication cost."""
    totals = {}
    for layout in product(s["capacity"],repeat=len(s["cpu"])):
        used = Counter()
        for node, need in zip(layout,s["cpu"]):
            used[node] += need
        if any(v>s["capacity"][k] for k,v in used.items()):
            continue
        transfer = sum(s["links"][f"{a}-{b}"] for a,b in zip(layout,layout[1:]) if a!=b)
        totals[layout] = sum(s["processing"])+transfer
    optimal = min(totals,key=totals.get)
    return {"placement":list(optimal),"delay_ms":totals[optimal]}


def wait(arrival, rate, count):
    """Compute Erlang-C waiting delay, with null for unstable queues."""
    offered = arrival/rate
    rho = offered/count
    if rho>=1:
        return None
    tail = offered**count/math.factorial(count)/(1-rho)
    normalization = sum(offered**k/math.factorial(k) for k in range(count))+tail
    return tail/normalization/(count*rate-arrival)


def marginal(s):
    """Compare stable replica counts using resource and queue-delay costs."""
    plans = {}
    for count in s["candidates"]:
        delay = wait(s["arrival"],s["rate"],count)
        plans[str(count)] = {"wait_s":delay,"cost":None if delay is None else s["resource"]*count+s["delay_cost"]*delay}
    feasible = [k for k,r in plans.items() if r["cost"] is not None]
    return {"plans":plans,"selected":min(feasible,key=lambda k:plans[k]["cost"])}


def aggregate(s):
    """Aggregate each flow at both processors before applying Erlang-C."""
    totals = {}
    for i,(node,count) in enumerate(s["cores"].items()):
        arrival = sum(rate*sh if i==0 else rate*(1-sh) for rate,sh in s["flows"])
        totals[node] = wait(arrival,s["rate"],count)+1/s["rate"]
    return {"totals":totals,"higher":max(totals,key=totals.get)}


AUDITS = {fn.__name__:fn for fn in (offload,latcost,penalty,path,rewards,variance,colocation,status,
          packing,option_queue,delay_size,one_queue,resources,fixed_chain,allocate,symmetry,roundtrip,
          full_placement,marginal,aggregate)}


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
