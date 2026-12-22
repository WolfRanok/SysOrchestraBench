"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['ppo_stability']=='shared_weights':
        selected.append("shared_weights_stabilize_ppo")
    if f['critic_ratio_confirmed']:
        selected.append("critic_ratio_confirmed")
    if f['actor_output']=='advantage':
        selected.append("actor_outputs_advantage")
    if f['q']-f['v']==3:
        selected.append("advantage_baseline")
    return {"selected": selected}
