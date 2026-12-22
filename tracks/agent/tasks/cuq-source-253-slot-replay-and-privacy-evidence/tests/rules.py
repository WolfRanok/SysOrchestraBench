"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['replay']=='per_slot':
        selected.append("slot_specific_replay")
    if f['future_forecast']:
        selected.append("state_forecasts_future_arrivals")
    if f['privacy_and_overhead_measured']:
        selected.append("privacy_cost_established")
    if f['first']=='previous_awt_gain' and f['later']=='slot_best_awt':
        selected.append("compare_awt_across_iterations")
    return {"selected": selected}
