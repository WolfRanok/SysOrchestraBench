"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['constraint_count'] == 9 and f['terminate_on_violation']:
        selected.append("violation_blocks_terminal")
    if f['step_signal_role'] == 'primary':
        selected.append("farm_easy_constraints")
    if f['final_multiplier']*(1-f['costs'][0]) > f['final_multiplier']*(1-f['costs'][1]):
        selected.append("lower_cost_more_reward")
    if f['retune_multiplier']:
        selected.append("dynamic_multiplier")
    return {"selected": selected}
