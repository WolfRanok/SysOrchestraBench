"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]
    def cost_reward(counter):
        if f['replicas'] == f['desired']:
            return 1
        return -counter if counter > 2 else 0

    def latency_reward(delay, counter):
        threshold = f['latency_limit']
        if delay <= threshold:
            return -delay
        return -counter * threshold if counter > 2 else -threshold

    selected = []
    if latency_reward(f['latency_below'], f['small_counter']) == -f['latency_below'] < 0:
        selected.append("below_limit_still_penalized")
    if cost_reward(f['small_counter']) == -f['small_counter']:
        selected.append("always_penalize_replica_gap")
    if cost_reward(f['large_counter']) < cost_reward(f['small_counter']) and latency_reward(f['latency_above'], f['large_counter']) < latency_reward(f['latency_above'], f['small_counter']):
        selected.append("escalate_after_two")
    if 'application_latency' not in f['reward_inputs']:
        selected.append("latency_has_no_policy_signal")
    return {"selected": selected}
