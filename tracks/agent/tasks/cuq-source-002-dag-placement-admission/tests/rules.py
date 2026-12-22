"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['used_ram']+f['new_ram']>f['ram'] or f['used_cpu']+f['new_cpu']>f['cpu']:
        selected.append("check_both_resources")
    if f['objective_equal_weights']:
        selected.append("equal_objective_weights")
    if f['network_has_overhead_variable']:
        selected.append("explicit_overhead_variable")
    if f['dependencies_must_be_ready']:
        selected.append("honor_dependencies")
    return {"selected": selected}
