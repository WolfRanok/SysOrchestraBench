"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['node_branch'] == 'gru' and f['memory_lifetime'] == 'within_slot':
        selected.append("condition_on_slot_history")
    if f['reset_boundary'] == 'slot_start':
        selected.append("reset_at_slot_boundary")
    if f['track_diminishing_cpu_frequency'] and f['latency_count'] != 'final_slot_assignment_count':
        selected.append("predict_from_cpu_frequency")
    if f['service_branch'] == 'linear' and f['node_branch'] == 'gru':
        selected.append("separate_fast_features")
    return {"selected": selected}
