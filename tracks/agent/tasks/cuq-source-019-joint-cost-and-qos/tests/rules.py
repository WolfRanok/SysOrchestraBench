"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['qos_kind']=='continuous_latency':
        selected.append("continuous_latency_metric")
    if f['quadratic_assignment_product'] and f['every_large_instance_intractable']:
        selected.append("quadratic_guarantees_intractability")
    if f['solver_rule']=='lexicographic':
        selected.append("lexicographic_cost_then_qos")
    if set(f['cost_terms'])=={'placement_fee','execution_time','energy'}:
        selected.append("composite_cost_components")
    return {"selected": selected}
