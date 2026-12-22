"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['over_limit_reward'] == -1:
        selected.append("exact_minus_one")
    if f['capacity_mask'] == 'spread_if_total_insufficient':
        selected.append("mask_spread_by_total")
    if [c+len(f['extra_actions']) for c in f['cluster_counts']] == [6,130]:
        selected.append("linear_action_count")
    if f['cost_formula'] == 'normalized_price_ratio':
        selected.append("normalized_price_ratio")
    return {"selected": selected}
