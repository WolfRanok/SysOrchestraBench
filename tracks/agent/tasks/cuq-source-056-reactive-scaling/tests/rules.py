"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    return [
        option for option, predicate in {
            "blend_cost_delay": "delay" in facts["objective_terms"],
            "sum_instance_cost": facts["objective_terms"] == ["instance_operational_cost"],
            "predict_surge": facts["load_input"] == "forecast",
            "outside_band": facts["delay_role"] == "hard_band"
                            and facts["scaling_trigger"] == "observed_band_violation",
        }.items() if predicate
    ]
