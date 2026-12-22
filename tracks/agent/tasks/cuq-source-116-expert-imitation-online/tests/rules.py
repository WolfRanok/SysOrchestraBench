"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['work']*f['earlier_tasks']/f['frequency'] < f['work']*f['final_tasks']/f['frequency']:
        selected.append("later_tasks_underestimated")
    if f['phase2'] == 'online_sac' and f['fine_tune_goal'] == 'correct_expert_assumptions':
        selected.append("online_phase_can_correct")
    if f['fine_tune_goal'] == 'minor_workload_changes':
        selected.append("cloning_already_near_optimal")
    if f['phase1'] == 'behavior_cloning' and f['initialization_goal'] == 'reduce_random_exploration':
        selected.append("initialize_from_expert")
    return {"selected": selected}
