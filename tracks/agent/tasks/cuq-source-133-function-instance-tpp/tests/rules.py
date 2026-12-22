"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['vertex'] == 'device_function_pair' and f['route'][0][0] == f['route'][2][0] and f['route'][0][1] != f['route'][2][1]:
        selected.append("separate_vertices_on_same_device")
    if f['objective'] == 'distance_then_energy':
        selected.append("shortest_route_then_energy")
    if f['candidate_time'] > f['deadline']:
        selected.append("deadline_is_hard")
    if len(f['required_functions']) < len(f['route']):
        selected.append("skip_a_function")
    return {"selected": selected}
