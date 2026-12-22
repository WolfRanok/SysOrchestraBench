"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]
    from math import exp

    selected = []
    if f['initial_must_be_feasible'] and f['swap_must_be_feasible']:
        selected.append("feasible_seed")
    if 0 < exp((f['current']-f['neighbor'])/f['temperature']) < 1:
        selected.append("accept_worse_probabilistically")
    if f['ranking_sums_all_links']:
        selected.append("sum_all_incident_links")
    if not f['space_for_full_path'] and f['overflow_rule'] == 'maximum_cut_node_and_edge_weights':
        selected.append("partition_when_full_path_fails")
    return {"selected": selected}
