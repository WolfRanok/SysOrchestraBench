"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['local_hop_ms'] == 0 < f['remote_hop_ms']:
        selected.append("locality_reduces_transfer")
    if f['processing_ms_extra_instance'] < f['processing_ms_before']:
        selected.append("replicas_speed_each_execution")
    if f['combined_load_wait_ms'] > f['low_load_wait_ms']:
        selected.append("merged_flows_raise_wait")
    if f['placement_limits_routes'] and f['routing_changes_workload']:
        selected.append("placement_routing_coupled")
    return {"selected": selected}
