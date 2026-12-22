"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['before_cores'] * f['rate_per_core'] <= f['arrivals'] < f['after_cores'] * f['rate_per_core']:
        selected.append("cores_restore_stability")
    if 0 < f['graph_delay_after_isolated_link_improvement'] < f['graph_delay_before']:
        selected.append("delay_reduction_raises_fitness")
    if f['service_time'] == 'one_over_fixed_per_service_core_rate' and set(f['queue_depends_on']) == {'routed_arrival', 'core_count'}:
        selected.append("separate_waiting_and_service")
    if f['method'] == 'polynomial_exact':
        selected.append("polynomial_global_guarantee")
    return {"selected": selected}
