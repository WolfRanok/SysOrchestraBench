"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['qos_quantifier']=='all_realizations':
        selected.append("robust_qos_family")
    if f['recourse_depends_on']=='nominal_only':
        selected.append("nominal_only_recourse")
    if max(abs(x-y) for x,y in zip(f['nominal'],f['probe']))<=f['width']:
        selected.append("componentwise_box_bound")
    if f['quadratic_implies_convex']:
        selected.append("quadratic_ensures_convexity")
    return {"selected": selected}
