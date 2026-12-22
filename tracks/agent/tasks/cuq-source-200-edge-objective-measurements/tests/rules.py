"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if 0 < f['arrival'] / (f['node_rate']/f['intensity']) < 1:
        selected.append("load_drives_wait")
    if f['aggregation'] == 'variance' and set(f['balance_resources']) == {'cpu','storage'}:
        selected.append("variance_for_balance")
    if f['intensity']/f['node_rate'] == f['node_rate']/f['intensity']:
        selected.append("inverted_service_rate")
    if f['node_power_inputs'] == ['maximum']:
        selected.append("constant_max_power")
    return {"selected": selected}
