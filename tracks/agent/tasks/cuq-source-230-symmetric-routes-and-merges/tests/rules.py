"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['goal'] == 'response_delay' and f['optimization'] == 'joint':
        selected.append("joint_latency_objective")
    if len(set(f['symmetric_path_capacities'])) == 1 and f['routing'] == 'even_on_symmetric_paths':
        selected.append("even_routing_symmetry")
    if f['delays'] == ['communication']:
        selected.append("communication_exclusive")
    if set(f['operations']) == {'merge','scale'} and {'queueing','communication'} <= set(f['delays']):
        selected.append("merge_and_scale")
    return {"selected": selected}
