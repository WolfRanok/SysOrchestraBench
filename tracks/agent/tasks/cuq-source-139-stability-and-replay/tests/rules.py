"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if 'oscillation' in f['reward_terms']:
        selected.append("discourage_oscillation")
    if f['dqn_replay']=='random_past_transitions':
        selected.append("random_replay_reduces_correlation")
    if f['ppo_clipping_goal']=='prefer_exploitation':
        selected.append("ppo_clip_prefers_exploitation")
    if f['training_mode']=='live_only':
        selected.append("direct_production_training_best")
    return {"selected": selected}
