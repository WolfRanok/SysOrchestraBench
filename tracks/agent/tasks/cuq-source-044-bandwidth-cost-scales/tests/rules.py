"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['assignment_terms'] == 'linear':
        selected.append("quadratic_is_lp")
    if f['objective_inputs'] == 'normalized':
        selected.append("normalize_before_weights")
    if f['payload']/f['cross_environment_bandwidth'] > f['payload']/f['within_environment_bandwidth']:
        selected.append("cross_environment_higher")
    if f['occupancy_target'] == 'consolidate':
        selected.append("variance_consolidates")
    return {"selected": selected}
