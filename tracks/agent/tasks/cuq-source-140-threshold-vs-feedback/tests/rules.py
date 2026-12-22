"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if set(f['learner_inputs']) == {'state','reward'}:
        selected.append("feedback_drives_adaptation")
    if f['threshold_policy'] == 'reactive' and set(f['static_risks']) == {'delay','overprovision'}:
        selected.append("reactive_threshold_tradeoff")
    if f['integration'] == 'drop_in':
        selected.append("drop_in_integration")
    if f['training'] == 'no_monitoring':
        selected.append("one_time_training")
    return {"selected": selected}
