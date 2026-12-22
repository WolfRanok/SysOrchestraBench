"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]
    from fractions import Fraction

    arrival = sum(Fraction(stream['rps'] * stream['percent'], 100) for stream in f['incoming'])

    selected = []
    if f['marginal_delay_policy'] == 'max_saving' and f['delay_target'] == 'per_request_max_path':
        selected.append("provision_by_stay_saving")
    if arrival < f['cores']*f['rate_per_core']:
        selected.append("load_below_capacity")
    if f['same_service_node_preference'] == 'dependency_locality':
        selected.append("same_service_for_dependency_links")
    if arrival == 8:
        selected.append("probability_weighted_aggregation")
    return {"selected": selected}
