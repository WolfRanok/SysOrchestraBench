"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['active_incremental_dynamic'] < f['idle_static']+f['idle_dynamic']:
        selected.append("active_has_lower_marginal")
    if f['overall_always_lowest_utilization']:
        selected.append("overall_always_low_util")
    if f['idle_static']+f['idle_dynamic'] < f['active_static']+f['active_total_dynamic']:
        selected.append("idle_has_lower_overall")
    if f['marginal_policy'] == 'balance':
        selected.append("marginal_pursues_balance")
    return {"selected": selected}
