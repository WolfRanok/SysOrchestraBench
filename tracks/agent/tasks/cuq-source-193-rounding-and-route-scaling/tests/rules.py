"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if set(f['bound_terms'])=={'propagation_ratio','processing_ratio'}:
        selected.append("bound_depends_on_two_ratios")
    if f['hardness_reduction']=='ufl' and f['fixed_deployment_polynomial']=='proven':
        selected.append("hardness_also_proves_route_polynomial")
    if f['rounding_changes_capacity'] and f['route_update']=='rescale_fractional_weights':
        selected.append("rescale_after_rounding")
    if f['always_strictly_suboptimal']:
        selected.append("never_reaches_optimum")
    return {"selected": selected}
