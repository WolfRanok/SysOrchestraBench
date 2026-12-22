"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if not f['throughput_constraint']:
        selected.append("assume_migration_harmless")
    if f['core_policy'] == 'max_marginal_stay_delay_reduction':
        selected.append("marginal_cores")
    if {'remaining_bandwidth', 'node_resources'} <= set(f['node_signals']) and f['same_service_aggregation']:
        selected.append("load_and_aggregation")
    if {'request_count', 'provisioning_iterations', 'candidate_nodes', 'preallocated_cores', 'shortest_paths'} <= set(f['complexity_factors']):
        selected.append("routing_complexity_cores")
    return {"selected": selected}
