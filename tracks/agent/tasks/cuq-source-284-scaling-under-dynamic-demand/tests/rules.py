"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['peak_mean'] > f['upper'] and f['lull_surplus']:
        selected.append("static_has_peak_and_lull_costs")
    if f['static_advantage']:
        selected.append("historical_static_is_superior")
    if f['dynamic_trigger'] == 'current_traffic':
        selected.append("adjust_to_current_traffic")
    if set(f['controlled']) == {'active_core_cost','mean_request_latency'}:
        selected.append("balance_cost_and_latency")
    return {"selected": selected}
