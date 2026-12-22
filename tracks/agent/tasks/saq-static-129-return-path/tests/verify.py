"""Independent audit calculations for the final SAQ batch."""

from decimal import Decimal
import json
import math
from pathlib import Path
from statistics import pvariance
import sys


def dag(s):
    """Recompute the dag report."""
    up=s["uplink"]
    second=s["inputs"][1]/up+s["cycles"][1]/s["edge"]
    edge=max(s["inputs"][0]/up+s["cycles"][0]/s["edge"],second)+s["cycles"][2]/s["edge"]
    energy=(s["inputs"][0]+s["inputs"][1])/up*s["tx"]
    cost=3*s["edge_fee"]+s["weights"][0]*edge+s["weights"][1]*energy
    return {"edge_finish_s":edge,"edge_cost":cost,"hybrid_local_j":s["coefficient"]*s["cycles"][0]*1e6*(s["local"]*1e9)**2}


def fog(s):
    """Recompute the fog report."""
    plans={}
    for key,hosts in s["plans"].items():
        used={n:[0,0] for n in s["nodes"]}
        comp=0
        for host,(cpu,mem,work) in zip(hosts,s["tasks"]):
            cap,ram,mips,zone=s["nodes"][host]
            used[host][0]+=cpu
            used[host][1]+=mem
            comp+=work/(mips*cap)
        comm=0
        for a,b,payload in s["edges"]:
            x,y=hosts[a],hosts[b]
            scope=0 if x==y else 1 if s["nodes"][x][3]==s["nodes"][y][3] else 2
            comm+=payload/s["bandwidth"][scope]
        variance=sum(pvariance([used[n][j]/s["nodes"][n][j] for n in used]) for j in range(2))/2
        score=sum(w*v for w,v in zip(s["weights"],[comm/s["normal"][0],comp/s["normal"][1],variance]))
        plans[key]={"comm":comm,"comp":comp,"variance":variance,"score":score}
    return {"plans":plans,"selected":min(plans,key=lambda k:plans[k]["score"])}


def greedy(s):
    """Recompute the greedy report."""
    delays={n:row[2]+1/row[3] for n,row in s["nodes"].items()}
    orders={"latency":sorted(delays,key=delays.get),"ram":sorted(delays,key=lambda n:(s["nodes"][n][0],-s["nodes"][n][1]))}
    plans={}
    for k,order in orders.items():
        free={n:x[1] for n,x in s["nodes"].items()}
        placement=[]
        for need in s["needs"]:
            n=next(n for n in order if free[n]>=need)
            free[n]-=need
            placement.append(n)
        latency=sum(delays[n] for n in placement[:s["priority_count"]])/s["priority_count"]
        plans[k]={"placement":placement,"latency_ms":latency,"meets_resilience":len(set(placement))>=s["min_hosts"]}
    return {"plans":plans,"selected":min((k for k in plans if plans[k]["meets_resilience"]),key=lambda k:plans[k]["latency_ms"])}


def spread(s):
    """Recompute the spread report."""
    cpu,mem=s["per"]
    remaining=s["replicas"]
    capacity={n:min(int(Decimal(str(c))/Decimal(str(cpu))),int(Decimal(str(m))/Decimal(str(mem)))) for n,(c,m,_,_) in s["hosts"].items()}
    chunk=min(min(capacity.values()),remaining-1)
    allocation=dict.fromkeys(s["hosts"],0)
    order=sorted(allocation,key=lambda n:-s["hosts"][n][0])
    while remaining:
        for n in order:
            take=min(chunk,remaining,capacity[n]-allocation[n])
            allocation[n]+=take
            remaining-=take
    return {"allocation":allocation,"cost":sum(s["hosts"][n][2] for n,c in allocation.items() if c),
            "latency_ms":sum(s["hosts"][n][3]*c for n,c in allocation.items())/s["replicas"]}


def return_path(s):
    """Recompute the return path report."""
    totals={}
    for n in s["entry"]:
        hosts=[n,"cloud","n1",n]
        duration=sum(s["processing"])
        for x,y,data in zip(hosts,hosts[1:],s["data"]):
            if x!=y:
                bw,prop=s["links"]["-".join(sorted((x,y)))]
                duration+=1000*data/bw+prop
        totals[n]=duration
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def hourly(s):
    """Recompute the hourly report."""
    cost=sum(rate*ms*units for rate,ms,units in s["rows"])*s["price"]*3600
    return {"cost":cost,"within":cost<=s["budget"]}


def joint(s):
    """Recompute the joint report."""
    def evaluate(plan):
        by_host={n:[0]*len(s["capacity"]) for n in s["nodes"]}
        for svc,hosts in plan.items():
            for n in hosts:
                for j,amount in enumerate(s["usage"][svc]):
                    by_host[n][j]+=amount
        v=sum(w*pvariance([row[j]/s["capacity"][j] for row in by_host.values()]) for j,w in enumerate(s["resource_weights"]))
        c=0
        for a,b,w in s["interactions"]:
            pairs=[0 if x==y else s["distance"]["-".join(sorted((x,y)))] for x in plan[a] for y in plan[b]]
            c+=w*sum(pairs)/len(pairs)
        return s["weight"]*c/s["normal"][0]+(1-s["weight"])*v/s["normal"][1]
    baseline=evaluate(s["base"])
    if "add" in s:
        totals={n:evaluate({**s["base"],s["add"]:[*s["base"][s["add"]],n]})-baseline for n in s["nodes"]}
    else:
        totals={"current":baseline,"proposed":evaluate(s["proposed"])}
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def signed(s):
    """Recompute the signed report."""
    plans={}
    for k,counts in s["plans"].items():
        delay=sum(1000/x for x in s["rates"])+(1000*s["payload"]/s["bandwidth"] if counts[1] else 0)
        power=sum(s["idle"]+s["busy_increment"]*n/s["cores"] for n in counts)
        score=s["weights"][0]*math.exp(-s["sigma"]*delay)-s["weights"][1]*power/len(counts)
        plans[k]={"delay_ms":delay,"watts":power,"score":score}
    return {"plans":plans,"selected":min(plans,key=lambda k:plans[k]["score"])}


def migration(s):
    """Recompute the migration report."""
    loads={k:[arrival/r for r in s["rates"]] for k,arrival in s["loads"].items()}
    base_cost=2*s["active"]+2*s["core"]+s["link_cost"]
    delays={k:None if max(loads[k])>=1 else 1000*sum(1/(r-arrival) for r in s["rates"])+s["link_ms"]
            for k,arrival in s["loads"].items()}
    migrates=loads["offpeak"][0]<s["threshold"] and max(loads["offpeak"])<1
    return {"delays":delays,"initial_cost":base_cost,"migrate_a":migrates,
            "offpeak_cost":s["active"]+2*s["core"] if migrates else base_cost}


def capacity(s):
    """Recompute the capacity report."""
    return {"feasible":[k for k,row in s["plans"].items() if all(n<=s["limit"] for n in row)]}


def edge_only(s):
    """Recompute the edge only report."""
    routes={}
    for k,bw in s["access"].items():
        routes[k]=sum(s["processing"])+1000*sum(s["interstage"])/s["edge_bw"]+2000*s["input"]/bw
    return {"edge_only_ms":routes}


def split_queue(s):
    """Recompute the split queue report."""
    def delay(rate,n,a):
        rho=a/(n*rate)
        return 1/rate+rho*rho/(a*(1-rho)**2)
    tail=delay(s["rates"][1],s["tail_cores"],s["load"])
    totals={}
    for name,parts in s["plans"].items():
        totals[name]=tail+sum(arrival/s["load"]*(delay(s["rates"][0],cores,arrival)+hops*s["hop_seconds"])
                              for cores,arrival,hops in parts)
    return {"totals":totals,"selected":min(totals,key=totals.get)}


def unstable(s):
    """Recompute the unstable report."""
    n=s["load"]//s["rate"]+1
    slacks=[c*s["rate"]-a for c,a in s["distributed"]]
    return {"central_instances":n,"central_ms":1000/(n*s["rate"]-s["load"])+s["link_ms"],
            "distributed_ms":None if min(slacks)<=0 else sum(a/s["load"]*(1000/k+i*s["link_ms"]) for i,((_,a),k) in enumerate(zip(s["distributed"],slacks))),
            "distributed_stable":min(slacks)>0}


def scale(s):
    """Recompute the scale report."""
    added=[math.ceil(sum(stage)*(s["new"]-s["old"])/s["old"]) for stage in s["counts"]]
    new=[[n+(addition if i==s["target"] else 0) for i,n in enumerate(stage)] for stage,addition in zip(s["counts"],added)]
    cost=sum(sum(n*c for n,c in zip(stage,s["cost"])) for stage in new)
    weights=[[n/sum(stage) for n in stage] for stage in new]
    delay=0
    for stage,p in zip(new,weights):
        for n,share in zip(stage,p):
            if share:
                load=share*s["new"]
                rho=load/(n*s["rate"])
                delay+=share*(1/s["rate"]+rho*rho/(load*n*(1-rho)))
    delay_ms=1000*delay+sum(a*b*s["links"][i][j] for i,a in enumerate(weights[0]) for j,b in enumerate(weights[1]))
    return {"added":added,"cost":cost,"delay_ms":delay_ms,"meets":s["target_ms"][0]<=delay_ms<=s["target_ms"][1]}


AUDITS = {fn.__name__: fn for fn in (dag, fog, greedy, spread, return_path, hourly, joint, signed, migration, capacity, edge_only, split_queue, unstable, scale)}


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
