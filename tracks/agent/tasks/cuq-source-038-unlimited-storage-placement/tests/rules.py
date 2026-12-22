"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['primary_speed'] >= f['secondary_speed'] and f['cross_payload'] / f['link_bandwidth'] >= f['local_transfer']:
        selected.append("split_cannot_improve")
    if f['objective'] == 'resource_utilization':
        selected.append("utilization_proof")
    if f['cross_payload'] / f['link_bandwidth'] > f['local_transfer']:
        selected.append("fast_link_still_costs")
    if f['selection'] == 'rank_compute_speed' and f['primary_speed'] >= f['secondary_speed']:
        selected.append("rank_by_compute")
    return {"selected": selected}
