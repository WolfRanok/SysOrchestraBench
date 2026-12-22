"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    from fractions import Fraction

    replicas = facts["reachable_m2_replicas"]
    b, c = replicas["B"], replicas["C"]
    return [
        option for option, predicate in {
            "c_gets_three_quarters": Fraction(c, b + c) == Fraction(3, 4),
            "b_gets_one_quarter": Fraction(b, b + c) == Fraction(1, 4),
            "b_gains_on_c_scale_in": all(
                Fraction(b, b + remaining) > Fraction(b, b + c)
                for remaining in range(1, c)
            ),
            "rerouter_scales_instances": facts["stage"] != "routing_only",
        }.items() if predicate
    ]
