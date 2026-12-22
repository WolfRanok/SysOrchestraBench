"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['solver_scope'] == 'independent':
        selected.append("independent_decisions")
    if f['unit'] == 'one_instance_per_core':
        selected.append("one_instance_per_core")
    if f['placement_changes_route_candidates'] and f['routing_changes_communication_cost']:
        selected.append("coupled_routes")
    if set(f['baseline_motivation']) == {'slo_overprovisioning', 'energy_waste'}:
        selected.append("avoid_overprovisioning")
    return {"selected": selected}
