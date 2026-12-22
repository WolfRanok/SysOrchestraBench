"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['consolidation'] == 'pool_queues':
        selected.append("pool_for_wait")
    if f['first_signals'] == ['communication_latency']:
        selected.append("initial_latency_only")
    if f['final_objectives'] == ['cost_over_noncritical_latency']:
        selected.append("final_cost_over_delay")
    if len(f['stages']) == 3 and set(f['overall']) == {'utilization','cost','end_to_end_constraint'}:
        selected.append("refine_under_deadlines")
    return {"selected": selected}
