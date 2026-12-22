"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if len(set(f['app_order'][:f['edge_slots']])) == 1 and f['remote_latency'] > f['edge_latency']:
        selected.append("later_app_disadvantage")
    if len(set(f['service_order'][:f['edge_slots']])) == 2:
        selected.append("interleave_apps")
    if len(set(f['app_order'][:f['edge_slots']])) > 1:
        selected.append("app_order_guarantees_balance")
    if f['identical_host_capacities'] and f['edge_latency'] == f['remote_latency']:
        selected.append("identical_hosts")
    return {"selected": selected}
