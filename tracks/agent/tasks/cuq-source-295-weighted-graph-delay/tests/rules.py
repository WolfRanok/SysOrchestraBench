"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if sum(w*d for w,d in zip(f['chain_percent'],f['chain_delay']))==1900:
        selected.append("weighted_mean")
    if f['load']==f['cores']*f['rate_per_core']:
        selected.append("strict_stability")
    if f['path_optimizer']=='independent':
        selected.append("independent_optimization_preserves_global_quality")
    if f['service_speed']=='fixed' and f['same_host_delay']==0 and f['link_delays'][0]*f['distances'][1]==f['link_delays'][1]*f['distances'][0]:
        selected.append("fixed_service_and_locality")
    if f['complexity']=='np_hard_facility_and_knapsack':
        selected.append("np_hard_combined_problem")
    return {"selected": selected}
