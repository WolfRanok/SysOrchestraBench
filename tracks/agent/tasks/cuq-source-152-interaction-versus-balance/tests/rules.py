"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]
    from statistics import pvariance

    selected = []
    if f['default_faster_than_ia'] == 'guaranteed':
        selected.append("default_always_lower_latency")
    if pvariance(f['ia_load']) > pvariance(f['balanced_load']):
        selected.append("ia_has_more_variance")
    if f['proportional_law'] == 'inverse_for_all':
        selected.append("all_services_inverse_law")
    if f['rsdql_basis'] == 'predict_transfer_time':
        selected.append("predictor_explains_advantage")
    return {"selected": selected}
