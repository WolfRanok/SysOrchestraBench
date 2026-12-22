"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['leiden_stages'].index('local_move') < f['leiden_stages'].index('refine') < f['leiden_stages'].index('aggregate') and f['refinement_goal'] == 'connected_quality_improving_groups':
        selected.append("refine_before_aggregate")
    if not f['leiden_fast_move']:
        selected.append("louvain_faster_by_design")
    if not f['louvain_aggregate_reversible']:
        selected.append("aggregation_hides_split")
    if f['scope'] == 'static_only':
        selected.append("leiden_static_only")
    return {"selected": selected}
