"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    p1, p2 = (sum(services.values()) for services in facts["processors"].values())
    dependent = ["m2", "m3"] in facts["dependencies"]
    return [
        option for option, predicate in {
            "normalize_by_eight": p1 == 8 and facts["processors"]["p1"]["m1"] > 1,
            "include_same_type_saving": dependent and p1 != p2,
            "minimum_is_eight": dependent and min(p1, p2) == 8,
            "ignore_same_type_saving": dependent and p1 == p2,
        }.items() if predicate
    ]
