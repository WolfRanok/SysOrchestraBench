"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['greedy'] == 'colocate_chain' and f['overload_increases_wait']:
        selected.append("greedy_exchanges_delays")
    if set(f['more_cores_effect']) == {'more_instances','less_center_delay','higher_success'}:
        selected.append("cores_can_improve_success")
    if set(f['more_arrivals_effect']) == {'longer_wait','lower_success'}:
        selected.append("higher_load_hurts")
    if f['joint_decisions'] and set(f['aes_jdr_vs_baselines']) == {'lower_delay','higher_success'}:
        selected.append("joint_improves_baselines")
    return {"selected": selected}
