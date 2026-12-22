"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    return [
        option for option, predicate in {
            "trace_edges": facts["edge_origin"] == "distributed_tracing"
                           and facts["edge_order"] == ["caller", "callee"],
            "complete_vector": facts["feature_scope"] == "all_microservices"
                               and facts["feature_order"] == ["cpu", "gpu"],
            "include_infrastructure": facts["node_scope"] != "application_microservices",
            "static_topology": facts["edge_origin"] == "static_analysis",
        }.items() if predicate
    ]
