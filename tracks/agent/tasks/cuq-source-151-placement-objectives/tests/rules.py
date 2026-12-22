"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    from fractions import Fraction
    from math import prod

    pair = facts["sample_pair"]
    cost = Fraction(pair["interaction"], prod(pair["replicas"])) * pair["host_distance"]
    return [
        option for option, predicate in {
            "zero_pair_cost": cost == 0,
            "equal_directional_rates": facts["directed_traffic_reported"],
            "weighted_occupancy_variances": facts["occupancy_aggregation"] == "weighted_variance_by_resource",
            "raw_imbalance_dominates": not facts["normalizes_components"],
        }.items() if predicate
    ]
