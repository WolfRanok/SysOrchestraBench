"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['completion_bias_at'] == 'last':
        selected.append("completion_bias_last_only")
    if -f['first_weight']*f['initial_delays_ms'][0] > -f['first_weight']*f['initial_delays_ms'][1]:
        selected.append("first_hop_access_cost")
    if f['uses_final_chain_latency_for_intermediate']:
        selected.append("intermediate_is_total_chain")
    if set(f['weights']) == {'delay','variance','energy'}:
        selected.append("weighted_multiple_objectives")
    return {"selected": selected}
