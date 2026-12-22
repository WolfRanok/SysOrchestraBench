"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['slo_fusion'] == 'broadcast_concat_before_convolution':
        selected.append("early_slo_fusion")
    if f['slo_scope'] == 'global' and f['slo_fusion'] == 'broadcast_concat_after_convolution' and f['output_layer'] == 'fully_connected':
        selected.append("late_slo_fusion")
    if f['llp_scope'] == 'global':
        selected.append("global_llp")
    if f['chain'] == 'dag' and f['topology_input'] == 'edge_index' and f['llp_scope'] == 'node':
        selected.append("graph_plus_node_llp")
    return {"selected": selected}
