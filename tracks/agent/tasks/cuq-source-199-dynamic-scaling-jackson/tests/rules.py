"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['scaling'] == 'fixed_count':
        selected.append("fixed_count_before_learning")
    if f['feedback'] == 'stepwise':
        selected.append("shape_sequential_feedback")
    if set(f['delay_parts']) == {'wait','compute','transmission'}:
        selected.append("model_three_delay_parts")
    if f['rl_decisions'] == ['routing']:
        selected.append("freeze_physical_plan_first")
    return {"selected": selected}
