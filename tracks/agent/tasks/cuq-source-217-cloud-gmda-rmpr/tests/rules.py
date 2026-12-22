"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['first'] == 'gmda' and f['prefer_single_processor'] and f['split_when_cpu_insufficient']:
        selected.append("prefer_colocation_fallback_split")
    if f['route_kind'] == 'deterministic':
        selected.append("deterministic_fixed_backend")
    if set(f['delay_parts']) == {'queue','processing','communication'}:
        selected.append("joint_delay_model")
    if f['pooling_basis'] == 'shared_mmc_and_expanded_capacity' and f['route_kind'] == 'probabilistic':
        selected.append("pooling_supports_multiple_replicas")
    return {"selected": selected}
