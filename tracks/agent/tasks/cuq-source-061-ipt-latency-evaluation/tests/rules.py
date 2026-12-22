"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['selection_ignores_proximity'] and f['ipt_latency']=='poor':
        selected.append("spread_hurts_locality")
    if f['greedy']=='rank_by_link_latency' and f['greedy_used_nodes']=='lower_observed':
        selected.append("network_ranking_concentrates")
    if f['louvain_alone_explains']:
        selected.append("louvain_alone_is_cause")
    if f['ipt']=='round_robin_within_ranked_communities' and f['selection_ignores_proximity']:
        selected.append("ipt_sorting_does_not_fix_links")
    return {"selected": selected}
