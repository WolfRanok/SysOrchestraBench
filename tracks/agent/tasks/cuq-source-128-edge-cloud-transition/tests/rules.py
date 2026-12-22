"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    from itertools import product

    pairs = list(product(facts["locations"], repeat=2))
    surviving = {pair for pair in pairs if pair[1] == "cloud"} if facts["successor_cloud_probability"] == 1 else set(pairs)
    return [
        option for option, predicate in {
            "four_weight_terms": len(pairs) == 4 and facts["weighting"] == "source_times_destination",
            "cloud_successor_terms": surviving == {("edge", "cloud"), ("cloud", "cloud")},
            "charge_previous_execution": facts["processing_scope"] != "successor_only",
            "weighted_edge_transfer": facts["processing_scope"] == "successor_only"
                                      and facts["cloud_edge_transfer"] == "destination_weighted",
        }.items() if predicate
    ]
