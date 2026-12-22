"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if set(f['resources']) == {'cpu','ram'}:
        selected.append("bound_total_host_usage")
    if all(h == f['hosts'][0] for h in f['hosts']):
        selected.append("homogeneous_hosts")
    if len([(cap-used)//need for cap,used,need in zip(f['hosts'][0],f['used'],f['replica'])]) == 2:
        selected.append("both_limit_replica_count")
    if f['objective'] == 'maximize_utilization':
        selected.append("utilization_is_primary")
    return {"selected": selected}
