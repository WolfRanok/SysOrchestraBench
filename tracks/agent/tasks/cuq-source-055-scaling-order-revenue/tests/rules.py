"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if len(set(f['operation_modes'].values())) == 1:
        selected.append("same_procedure_all_hosts")
    if f['phases'].index('reduce') < f['phases'].index('increase'):
        selected.append("reduce_before_increase")
    if f['restrict_to_current_or_successor_hosts']:
        selected.append("restrict_to_chain_hosts")
    if f['revenue_weight'] == 'sum_incoming_forwarding_probabilities':
        selected.append("weight_by_incoming_routes")
    return {"selected": selected}
