"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if set(f['goals']) == {'latency','load_balance','energy'}:
        selected.append("several_conflicting_goals")
    if f['placement_constraints_routes'] and f['traffic_guides_deployment']:
        selected.append("placement_and_routes_interact")
    if f['method'] == 'learn_dynamic_policy':
        selected.append("learn_for_changing_environment")
    if not f['separate_can_model_link_delay']:
        selected.append("separation_ignores_all_link_delay")
    return {"selected": selected}
