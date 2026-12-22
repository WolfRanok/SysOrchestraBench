"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['assignment_count']==1:
        selected.append("exactly_one_assignment")
    if f['objective']=='average_individual_service_latency':
        selected.append("average_individual_services")
    if f['resource_dimensions']=='compute_memory_only':
        selected.append("prove_bandwidth_omitted")
    if f['approved_locations']['a']==['edge']:
        selected.append("respect_approved_locations")
    return {"selected": selected}
