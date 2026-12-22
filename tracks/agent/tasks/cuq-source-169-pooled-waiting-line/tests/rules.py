"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]
    from fractions import Fraction
    from math import factorial
    mu = f['mu']
    c = len(f['streams'])
    arrival = sum(f['streams'])
    offered = Fraction(arrival, mu)
    tail = offered**c / (factorial(c) * (1 - offered/c))
    pooled = tail / (sum(offered**i / factorial(i) for i in range(c)) + tail) / (c*mu-arrival)
    separate = sum(Fraction(r*r, mu*(mu-r)) for r in f['streams'])/arrival

    selected = []
    if pooled <= separate/2:
        selected.append("pooled_wait_bound")
    if f['shared_line'] and pooled<separate:
        selected.append("idle_server_takes_next")
    if len(set(f['streams']))==1 and pooled==separate/2:
        selected.append("equal_arrivals_force_equality")
    if f['each_service_time']=='decreases':
        selected.append("faster_service_per_request")
    return {"selected": selected}
