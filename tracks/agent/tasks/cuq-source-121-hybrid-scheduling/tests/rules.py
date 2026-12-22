"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    return [
        option for option, predicate in {
            "unique_compatible": facts["nodes_per_instance"] == 1 and facts["require_type_support"],
            "focus_on_intranode_links": "same_node" in facts["bandwidth_scopes"],
            "provider_occupancy": facts["occupancy_scope"] == "per_node" and all(
                {"cpu", "memory"} <= limits.keys() for limits in facts["occupancy_limits"].values()
            ),
            "global_memory_average": facts["memory_overcommit"] and facts["occupancy_scope"] == "global",
        }.items() if predicate
    ]
