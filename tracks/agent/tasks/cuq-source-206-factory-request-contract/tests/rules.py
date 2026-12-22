"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['dependencies'] == 'strong_data' and f['solver_scope'] == 'joint':
        selected.append("data_couples_plan")
    if f['request_completion'] == 'all_chain_services':
        selected.append("complete_after_chain")
    if f['placement_unit'] == 'cpu_core' and f['node_core_budget'] == 'finite':
        selected.append("core_granularity")
    if f['singular_priority_bottleneck']:
        selected.append("priorities_outrank_dependencies")
    return {"selected": selected}
