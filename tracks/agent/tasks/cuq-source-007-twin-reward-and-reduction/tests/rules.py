"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if 'predicted_next_resources' in f['reward_inputs']:
        selected.append("forecast_shapes_reward")
    if f['model_role']=='synthetic_replay':
        selected.append("synthetic_replay_primary")
    if {'full_connectivity','omit_transmission'}<=set(f['gap_assumptions']):
        selected.append("reduction_requires_two_assumptions")
    if f['actor_objective']=='minimize_td_error':
        selected.append("actor_minimizes_td")
    return {"selected": selected}
