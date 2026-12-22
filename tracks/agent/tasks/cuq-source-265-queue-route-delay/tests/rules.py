"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    from fractions import Fraction
    from math import factorial

    incoming = facts["external_rps"] + Fraction(
        facts["upstream_rps"] * facts["upstream_forward_percent"], 100
    )
    cores = facts["cores"]
    mu = facts["per_core_rps"]
    load = incoming / mu

    def response(workers):
        tail = load ** workers / factorial(workers) / (1 - load / workers)
        normalizer = sum(load ** i / factorial(i) for i in range(workers)) + tail
        return Fraction(1, mu) + tail / normalizer / (workers * mu - incoming)

    return [
        option for option, predicate in {
            "external_only": incoming == facts["external_rps"],
            "extra_core_reduces_intensity": (
                0 < incoming / ((cores + 1) * mu) < incoming / (cores * mu) < 1
                and response(cores + 1) < response(cores)
            ),
            "communication_embedded": "transfer" in facts["center_delay_components"],
            "local_hop_saves_transfer": facts["same_host_transfer_ms"] == 0 < facts["cross_host_transfer_ms"],
        }.items() if predicate
    ]
