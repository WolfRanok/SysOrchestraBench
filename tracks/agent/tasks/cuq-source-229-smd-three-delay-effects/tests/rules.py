"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['symmetric_paths'] and f['routing']=='even':
        selected.append("even_on_symmetry")
    if f['local_link_ms']==0<f['cross_link_ms']:
        selected.append("dependency_merge_removes_link")
    if f['mu_after']>f['mu_before']:
        selected.append("scaling_raises_core_speed")
    if f['pool_queue_benefit']:
        selected.append("shared_pool_supports_same_type_merge")
    return {"selected": selected}
