"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['sharing']=='same_terminal_signal':
        selected.append("equal_credit_signal")
    if f['baseline']=='immediate_cost':
        selected.append("immediate_baseline_can_vary")
    if 0<=f['new_cost']<f['best_cost'] and f['bonus']==10 and f['updates_record']:
        selected.append("new_record_changes_bonus")
    if f['early_high_transfer'] and f['sharing']=='same_terminal_signal' and f['new_cost']<f['best_cost']:
        selected.append("early_cost_does_not_block_credit")
    return {"selected": selected}
