"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['cloud_edge_exponent'] == 0:
        selected.append("cloud_insensitive_to_servers")
    if f['revisit_cloud_only']:
        selected.append("reallocate_all_neighbors")
    if f['branch_size_fixed'] and f['placement_edge_exponent'] > f['cloud_edge_exponent']:
        selected.append("edge_dominates_with_servers")
    if f['guarantee'] == 'global_joint_optimum':
        selected.append("mutual_global_optimum")
    return {"selected": selected}
