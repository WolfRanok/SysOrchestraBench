"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]
    from fractions import Fraction

    delays = [
        Fraction(1, count * f['single_core_rate'] - f['arrival_rate'])
        for count in f['replica_counts']
    ]

    selected = []
    if f['reduction'] == {'from': 'uncapped_facility_location', 'facility': 'replica_placement', 'customer': 'routing_allocation'}:
        selected.append("facility_reduction")
    if set(f['bound_terms']) == {'service_delay_ratio', 'propagation_delay_ratio'}:
        selected.append("two_bound_components")
    if delays[0] - delays[1] > delays[1] - delays[2] > 0:
        selected.append("diminishing_delay_returns")
    if f['rounding_examples']['integer'] <= f['rounding_examples']['relaxed']:
        selected.append("never_round_up")
    return {"selected": selected}
