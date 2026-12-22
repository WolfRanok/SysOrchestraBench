"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['outer_split'] == 'train':
        selected.append("outer_uses_training_split")
    if f['goal'] == 'rapid_adaptation' and f['inner_steps'] == 'few':
        selected.append("few_step_adaptation")
    if f['outer_relation'] == 'another_task' and f['outer_split'] == 'train':
        selected.append("outer_cross_task")
    if f['task_unit'] == 'end_to_end_chain':
        selected.append("define_task_by_chain")
    return {"selected": selected}
