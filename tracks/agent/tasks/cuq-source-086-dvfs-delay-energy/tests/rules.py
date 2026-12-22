"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['path_fixed'] and set(f['network_inputs']) == {'host_sequence','static_link_delay'}:
        selected.append("fixed_path_network_unchanged")
    if f['local_network_delay'] == f['local_queue_delay'] == 0:
        selected.append("colocation_zeroes_wait")
    if (f['utilization']*f['frequencies'][1]**2)*4 == f['utilization']*f['frequencies'][0]**2:
        selected.append("quadratic_energy")
    if f['frequency_service_effect'] == 'secondary':
        selected.append("frequency_secondary")
    return {"selected": selected}
