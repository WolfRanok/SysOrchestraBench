"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]
    terminal = f['epsilon'] if f['delay']<=f['record'] or f['delay']<f['previous'] else 0

    selected = []
    if f['increment']>0:
        selected.append("step_reward_encourages_feasibility")
    if f['completed'] and terminal >= f['epsilon']:
        selected.append("epsilon_unconditional")
    if f['delay']>max(f['previous'],f['record']) and terminal==0:
        selected.append("worse_than_both_zero")
    if not f['intermediate_kept']:
        selected.append("discard_intermediate_phase")
    return {"selected": selected}
