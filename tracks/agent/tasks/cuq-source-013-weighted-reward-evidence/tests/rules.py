"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['network_latency_cause']=='discount_factor':
        selected.append("discount_explains_network_loss")
    if set(f['reward_terms'])=={'response_time','utilization'}:
        selected.append("reward_trades_off_terms")
    if f['q_model_reason']=='network_latency':
        selected.append("dqn_chosen_for_network")
    if f['cpu_efficiency']!=f['network_efficiency'] and f['separate_features_required']:
        selected.append("feature_separation_proven")
    return {"selected": selected}
