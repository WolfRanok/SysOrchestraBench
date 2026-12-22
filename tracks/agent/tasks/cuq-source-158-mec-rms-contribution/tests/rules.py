"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if len(f['service_properties']) == 4:
        selected.append("edge_adaptability")
    if set(f['decisions']) == {'deployment','routing'}:
        selected.append("joint_rms_decisions")
    if f['replica_model'] == 'multiple':
        selected.append("include_multiple_replicas")
    if f['objective'] == 'cloud_offload_energy':
        selected.append("cloud_energy_primary")
    return {"selected": selected}
