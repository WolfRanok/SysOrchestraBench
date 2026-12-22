"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['earlier_successes']/f['n'] <= 0:
        selected.append("positive_feedback_only_at_end")
    if f['actor'] == f['critic'] == 'lstm':
        selected.append("recurrent_actor_and_critic")
    if f['earlier_successes']/f['n'] > 0 and f['completed_chain_required_for_delay_bonus']:
        selected.append("two_stage_feedback")
    if f['record'] < f['current'] < f['previous'] and 1 + (f['previous']-f['current'])/10 > 0:
        selected.append("local_improvement_rewards")
    return {"selected": selected}
