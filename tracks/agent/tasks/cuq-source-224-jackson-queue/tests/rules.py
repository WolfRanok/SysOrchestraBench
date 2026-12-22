"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    from fractions import Fraction
    from math import factorial

    arrivals = facts["arrival_rps"]
    mu = facts["service_rps_per_container"]
    c = max(facts["container_counts"])
    load = Fraction(arrivals, mu)

    def wait(arrival_load, workers):
        rho = arrival_load / workers
        tail = arrival_load ** workers / factorial(workers) / (1 - rho)
        normalizer = sum(arrival_load ** i / factorial(i) for i in range(workers)) + tail
        return tail / normalizer / (workers * mu - arrival_load * mu)

    first, middle, last = [Fraction(rate, mu) for rate in facts["waiting_probe_arrivals_rps"]]
    low_slope = (wait(middle, c) - wait(first, c)) / (middle - first)
    high_slope = (wait(last, c) - wait(middle, c)) / (last - middle)
    return [
        option for option, predicate in {
            "inverse_utilization": load / c > 1,
            "strict_spare_capacity": min(facts["container_counts"]) * mu == arrivals and c * mu > arrivals,
            "rising_wait": set(facts["system_time_components"]) == {"wait", "service"}
                           and facts["waiting_delay_model"] == "erlang_c"
                           and high_slope > low_slope > 0,
            "more_containers_slower": wait(load, c + 1) > wait(load, c),
        }.items() if predicate
    ]
