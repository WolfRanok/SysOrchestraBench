"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['bidirectional_scope'] == 'single_cell':
        selected.append("both_times_in_cell")
    if f['gat_inputs'] == ['previous_hidden_state'] and f['recurrence_input'] == 'graph_enhanced_previous_hidden':
        selected.append("enhance_previous_hidden")
    if f['heads'] == 'independent_aggregate_all':
        selected.append("aggregate_all_heads")
    if 'current_raw_resource' in f['gat_inputs']:
        selected.append("raw_load_into_attention")
    return {"selected": selected}
