"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['scaling_method'] == 'differentiate_continuous':
        selected.append("differentiate_continuous_count")
    if f['policy'] == 'independent_policies':
        selected.append("train_independent_placements")
    if f['constraint_signal'] == 'lagrange_overflow_penalty':
        selected.append("penalize_overflow")
    if f['instance_counts'] == 'positive_integers' and f['scaling_method'] == 'compare_one_instance_neighbors' and f['cost_probes']['3'] < min(f['cost_probes']['2'], f['cost_probes']['4']):
        selected.append("check_discrete_neighbors")
    return {"selected": selected}
