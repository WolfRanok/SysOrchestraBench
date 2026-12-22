"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    return [
        option for option, predicate in {
            "combine_delay_cores": set(facts["terms"]) == {
                "inverse_communication_delay", "allocated_successor_cores"
            },
            "alpha_prioritizes_delay": facts["alpha_term"] == "inverse_communication_delay",
            "delay_only_best": facts["best_reported_alpha"] == 1,
            "normalize_service_cores": facts["core_denominator"] == "all_instances_of_target_service",
        }.items() if predicate
    ]
