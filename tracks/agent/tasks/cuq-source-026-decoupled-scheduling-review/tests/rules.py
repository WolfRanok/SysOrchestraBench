"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['heterogeneous_nodes_excluded']:
        selected.append("heterogeneity_is_main_gap")
    if 'decoupled_modules' in f['identified_gaps']:
        selected.append("decoupled_hurts_joint_search")
    if f['heuristics_require_complete_state']:
        selected.append("complete_state_required")
    if 'placement_then_routing' in f['identified_gaps']:
        selected.append("sequential_misses_coupling")
    return {"selected": selected}
