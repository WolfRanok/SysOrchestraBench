"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]
    required = -(-f['partition_rps'] // f['per_core_rps'])

    selected = []
    if sum(f['flow_rates']) % len(f['processors']) == 0 and f['partition_method'] == 'exact_equal':
        selected.append("guarantee_perfect_partitions")
    if f['processors'][0] < required <= sum(f['processors']) and f['insufficient_policy'] == 'split_residual':
        selected.append("split_if_first_host_short")
    if f['partition_method'] == 'heuristic_tuple_merge':
        selected.append("heuristic_number_partition")
    if f['insufficient_policy'] == 'reassign_whole':
        selected.append("move_whole_if_short")
    return {"selected": selected}
