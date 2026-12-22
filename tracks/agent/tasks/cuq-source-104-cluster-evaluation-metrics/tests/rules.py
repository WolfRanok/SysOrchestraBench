"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['cost']['karmada_greedy'] > f['cost']['cost_aware_rl']:
        selected.append("karmada_cost_disadvantage")
    if f['gini']['latency_greedy'] < f['gini']['best_inequality_rl']:
        selected.append("heuristic_best_equality")
    if f['ds_ppo_inequality_reject_percent'] < 0.01 and f['gini']['best_inequality_rl'] < f['gini']['latency_greedy']:
        selected.append("lowest_reject_wins_equality")
    if f['gini']['best_inequality_rl'] < f['gini']['latency_greedy']:
        selected.append("rl_dominates_every_metric")
    return {"selected": selected}
