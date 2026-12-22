"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]
    mu = f['symmetric_mu']
    uneven_wait = sum(rate/(mu*(mu-rate)) for rate in f['uneven_arrivals'])
    even_wait = sum(rate/(mu*(mu-rate)) for rate in f['even_arrivals'])

    selected = []
    if uneven_wait >= even_wait and f['assumption'] == 'identical_services':
        selected.append("even_minimizes_under_symmetry")
    if uneven_wait > even_wait:
        selected.append("jensen_uses_convexity")
    if f['asymmetric_comparison'] == 'all_strictly_worse':
        selected.append("all_asymmetry_strictly_worse")
    if f['routing_method'] == 'independent_complex':
        selected.append("independent_complex_routing")
    return {"selected": selected}
