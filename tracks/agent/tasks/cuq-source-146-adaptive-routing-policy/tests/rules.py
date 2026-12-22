"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if set(f['adapted']) == {'paths','allocations'}:
        selected.append("adapt_paths_and_allocation")
    if f['guarantee'] == 'global_all_loads':
        selected.append("global_optimum_guaranteed")
    if f['controller'] == 'online_rl' and f['source'] == 'live_feedback':
        selected.append("learn_from_live_interaction")
    if f['static_sufficient']:
        selected.append("decomposition_makes_static_near_optimal")
    return {"selected": selected}
