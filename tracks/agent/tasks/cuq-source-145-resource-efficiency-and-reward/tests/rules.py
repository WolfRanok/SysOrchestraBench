"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['resource_type_bonus']=='cpu':
        selected.append("cpu_preference_follows_from_efficiency")
    if set(f['reward_terms'])=={'negative_latency','positive_utilization'}:
        selected.append("weights_trade_off_objectives")
    if f['network_gain_explanation']=='discount_factor':
        selected.append("discount_explains_network_robustness")
    if len(set(f['efficiency']))==1:
        selected.append("efficiency_uniform")
    return {"selected": selected}
