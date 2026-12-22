"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['fast_host_network_penalty']:
        selected.append("fast_hosts_not_enough")
    if f['placements_change_path'] and f['routes_change_load']:
        selected.append("joint_decisions")
    if f['after_center'] < f['before_center']:
        selected.append("redirect_to_new_capacity")
    if f['always_separate']:
        selected.append("always_distribute_dependencies")
    return {"selected": selected}
