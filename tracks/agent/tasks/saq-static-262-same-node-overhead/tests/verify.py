"""Recompute frozen SAQ audit reports independently."""

from collections import Counter
import json
import math
from pathlib import Path
import sys


def q(s):
    """Recompute a single Q-learning update."""
    return {"value": s["old"]+s["alpha"]*(s["reward"]+s["gamma"]*s["next"]-s["old"])}


def main_path(s):
    """Rank dependency paths, rank servers and fit the highest workload services."""
    weights = {k:sum(s["work"][n] for n in v)+sum(s["data"][f"{a}-{b}"] for a,b in zip(v,v[1:])) for k,v in s["paths"].items()}
    priorities = {k:cpu+max(links) for k,(cpu,links,_) in s["hosts"].items()}
    preferred = sorted(k for k,v in priorities.items() if v==max(priorities.values()))
    chosen = s["paths"][max(weights,key=weights.get)]
    return {"weights":weights,"priorities":priorities,"preferred":preferred,
            "placements":{k:sorted(sorted(chosen,key=s["work"].get,reverse=True)[:s["hosts"][k][2]]) for k in preferred}}


def attention(s):
    """Compute and average neighbor-attention heads."""
    heads = []
    for w in s["weights"]:
        vectors = [[sum(a*b for a,b in zip(row,x)) for row in w] for x in s["vectors"]]
        origin, *neighbors = vectors
        exps = [math.exp(sum(a*b for a,b in zip(origin,n))) for n in neighbors]
        heads.append([sum(k*n[i] for k,n in zip(exps,neighbors))/sum(exps) for i in range(2)])
    return {"vector":[sum(h[i] for h in heads)/len(heads) for i in range(2)]}


def topology(s):
    """Classify which frozen graph exposes branching dependencies."""
    degrees = {k:max(Counter(a for a,_ in links).values()) for k,links in s["graphs"].items()}
    return {"application":max(degrees,key=degrees.get),"reason":"cross-service-dependencies"}


def cache(s):
    """Evaluate image caching, CPU sharing and energy."""
    totals = {}
    for k, hosts in s["plans"].items():
        total = 0
        for host,(work,data,image) in zip(hosts,s["services"]):
            speed,power,bandwidth,cached = s["nodes"][host]
            compute = work*hosts.count(host)/speed
            network = 8*(data+(0 if image in cached else s["images"][image]))/bandwidth
            total += s["weight"]*(compute+network)+power*compute
        totals[k] = total
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def deadline(s):
    """Test end-to-end path deadlines."""
    totals = {k:sum(a/b for a,b in zip(s["work"],speed))+sum(prop)+s["data"]/bandwidth
              for k,(speed,prop,bandwidth) in s["paths"].items()}
    return {"totals":totals,"feasible":[k for k,v in totals.items() if v<=s["limit"]]}


def observed(s):
    """Score post-action latency."""
    return {"reward":s["base"]-s["weight"]*s["after"]}


def serial(s):
    """Compare serial placements with and without transfer."""
    base = sum(1000/r for r in s["rates"])
    totals = {k:base+(1000*s["data"]/s["bandwidth"] if remote else 0) for k,remote in s["plans"].items()}
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def pool(s):
    """Apply the stated pooling theorem and optionally compute intensity."""
    selected = min(s["plans"],key=lambda k:len(s["plans"][k]))
    result = {"selected":selected,"reason":"shared-queue"}
    if "rate" in s:
        result["intensity"] = {k:[arrival/(count*s["rate"]) for arrival,count in v] for k,v in s["plans"].items()}
    return result


def sym_route(s):
    """Apply the stated symmetry and convexity rule."""
    return {"selected":min(s["plans"],key=lambda k:max(s["plans"][k])-min(s["plans"][k])),
            "reason":"convex-delay"}


def weighted_chain(s):
    """Evaluate weighted queue sojourn and both communication legs."""
    load = s["load"]
    first, local, distant, last = [s["speed"][n]/s["work"][i] for i,n in [(0,"n1"),(1,"n1"),(1,"n2"),(2,"n2")]]
    totals = {k:1/(first-load)+p/(local-p*load)+(1-p)/(distant-(1-p)*load)+1/(last-load)+
              ((1-p)*s["data"][0]+p*s["data"][1])/s["bandwidth"] for k,p in s["splits"].items()}
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def queue_proxy(s):
    """Compute the two stated utilization and queue proxy measures."""
    plans = {}
    for k,(n,rate) in s["plans"].items():
        rho = s["load"]/(n*rate)
        proxy = (n*rho)**n*rho/(math.factorial(n)*(1-rho)**2)
        plans[k] = {"rho":rho,"proxy":proxy}
    return {"plans":plans,"selected":min(plans,key=lambda k:plans[k]["proxy"])}


def cores(s):
    """Find the strict-stability minimum."""
    count=s["load"]//s["rate"]+1
    result={"cores":count}
    if "hosts" in s:
        result["selected"]=min((k for k,v in s["hosts"].items() if v>=count),key=s["hosts"].get)
    return result


def power(s):
    """Compute calibrated node power."""
    return {"watts":s["idle"]+s["util"]*(s["busy"]-s["idle"])}


def same(s):
    """Compare placement communication decisions."""
    return {"selected":"same" if s["weight"]*s["distance"]>0 else "either"}


def path_delay(s):
    """Compute delay along the fixed path."""
    return {"delay_ms":sum(s["processing"])+sum(s["links"][f"{a}-{b}"] for a,b in zip(s["path"],s["path"][1:]))}


def dependency(s):
    """Count colocated dependencies."""
    return {"degree":sum(s["dependency"][node] for node in s["resident"])}


def network_cost(s):
    """Compute deployment cost and stated latency approximation."""
    rho=s["load"]/(s["instances"]*s["rate"])
    delay=1000*(1/s["rate"]+rho**2/(s["load"]*s["instances"]*(1-rho)))
    return {"cost":s["instances"]*s["unit_cost"],"delay_ms":delay,"meets":s["target"][0]<=delay<=s["target"][1]}


def scale(s):
    """Apply the proportional growth rule."""
    return {"add":round((s["next"]-s["last"])/s["last"]*s["instances"])}


AUDITS = {audit.__name__: audit for audit in (
    q, main_path, attention, topology, cache, deadline, observed, serial,
    pool, sym_route, weighted_chain, queue_proxy, cores, power, same,
    path_delay, dependency, network_cost, scale,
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
    elif isinstance(expected, list):
        if len(actual) != len(expected):
            raise ValueError(f"{path}: incorrect length")
        for index, value in enumerate(expected):
            compare(actual[index], value, f"{path}[{index}]")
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
