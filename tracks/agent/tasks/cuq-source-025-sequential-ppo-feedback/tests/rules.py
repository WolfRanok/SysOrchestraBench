"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['heuristic'] == 'hosts':
        selected.append("heuristic_picks_hosts")
    if {'latency','load_variance','invalid_actions'} <= set(f['feedback']):
        selected.append("intermediate_feedback")
    if f['training'] == 'complete_monte_carlo_trajectory':
        selected.append("collect_full_request")
    if f['policy'] == 'multiple_instances_per_action':
        selected.append("bundle_atomic_deploy")
    return {"selected": selected}
