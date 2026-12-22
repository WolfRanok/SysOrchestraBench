"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['goal'] == 'average_wait' and f['heterogeneous_hosts']:
        selected.append("focus_iot_wait")
    if f['policy'] == 'learned_without_handcrafted_placement_rules':
        selected.append("learn_adaptive_deployment")
    if all(n == 0 for n in f['reported_reductions'].values()):
        selected.append("parity_with_baselines")
    if f['device_location'] == 'fixed' and f['application_preferences'] == 'fixed':
        selected.append("static_device_and_preferences")
    return {"selected": selected}
