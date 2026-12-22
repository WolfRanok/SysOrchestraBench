"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['independent_deploy'] and set(f['scaling']) == {'horizontal', 'vertical'}:
        selected.append("individual_scaling")
    if f['resource_management'] == 'simpler_than_monolith':
        selected.append("simplifies_resource_operations")
    if f['request_execution'] == 'single_service':
        selected.append("single_service_per_request")
    if f['results']['avg_latency'] == 'lower' and f['results']['success_rate'] == 'higher' and set(f['results']['strong_conditions']) == {'higher_arrivals', 'larger_graphs'}:
        selected.append("reported_helas_benefit")
    return {"selected": selected}
