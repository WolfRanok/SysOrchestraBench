"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if sum(f['counts'])==f['host_cores']:
        selected.append("cap_total_instances")
    if f['search']=='exact_global':
        selected.append("ddpg_exact_milp")
    if f['code_generator']=='llm_rag_reasoning' and f['arrival']<f['replicas']*f['per_replica_rate']:
        selected.append("generated_code_and_feasibility")
    if set(f['delay_terms'])=={'processing','propagation'} and f['routes_determine_links']:
        selected.append("combine_processing_propagation")
    return {"selected": selected}
