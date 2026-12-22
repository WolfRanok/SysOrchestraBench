"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['concentration_can_hurt']:
        selected.append("concentration_can_hurt")
    if f['communication_needs'] in f['state_fields']:
        selected.append("state_alone_is_sufficient")
    if set(f['objectives']) == {'interaction','imbalance'}:
        selected.append("balance_competing_objectives")
    if f['co_locate_only_if_capacity']:
        selected.append("check_capacity_before_colocate")
    return {"selected": selected}
