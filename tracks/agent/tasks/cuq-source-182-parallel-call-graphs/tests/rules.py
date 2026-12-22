"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if not f['communication_overhead'] and not f['resource_contention']:
        selected.append("independence_removes_overhead")
    if f['graph'] == 'dag' and f['communication_overhead'] and f['decision_scope'] == 'joint':
        selected.append("dag_dependencies_matter")
    if f['decision_scope'] == 'separate_sufficient':
        selected.append("separate_is_global")
    if f['routing_granularity'] == 'container_instance' and f['analysis'] == 'critical_paths':
        selected.append("critical_paths_and_containers")
    return {"selected": selected}
