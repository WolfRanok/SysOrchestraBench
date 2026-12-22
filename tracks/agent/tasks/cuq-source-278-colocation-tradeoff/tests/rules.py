"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['local']['network_ms'] < f['distributed']['network_ms'] and f['local']['queue_ms'] > f['distributed']['queue_ms']:
        selected.append("network_vs_load")
    if set(f['varied_factors']) == {'capital_cost', 'energy_cost'}:
        selected.append("capital_vs_energy")
    if 'licensing' in f['varied_factors']:
        selected.append("license_vs_platform")
    if 'physical_security' in f['varied_factors']:
        selected.append("physical_vs_topology")
    return {"selected": selected}
