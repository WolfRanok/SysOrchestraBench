"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    return [
        option for option, predicate in {
            "zero_diagonal": all(row[node] == 0 for node, row in facts["propagation_ms"].items()),
            "fractional_instances": facts["instance_domain"] != "nonnegative_integer",
            "uniform_arrivals": facts["arrival_process"] == "uniform",
            "per_host_capacity": facts["cores_per_instance"] == 1
                                 and facts["capacity_scope"] == "per_node_all_services",
        }.items() if predicate
    ]
