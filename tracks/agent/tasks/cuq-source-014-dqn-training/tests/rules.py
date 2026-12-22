"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f.get('value_model') == 'reward_inference':
        selected.append("reward_inference")
    if f['value_model'] == 'neural_q' and f['table_feasibility'] == 'too_large':
        selected.append("approximate_q")
    if f['replay_sampling'] == 'random_transitions':
        selected.append("random_replay")
    if f['target_network'] == 'exploration':
        selected.append("target_exploration")
    return {"selected": selected}
