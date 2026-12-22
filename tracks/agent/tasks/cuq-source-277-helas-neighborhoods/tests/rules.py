"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if set(f['scaling_steps']) == {-1, 1}:
        selected.append("one_core_step")
    if f['crossover_scope'] == 'random_whole_host_swap':
        selected.append("whole_host_crossover")
    if f['swap_mode'] == 'different_services_equal_cores':
        selected.append("swap_equal_cores")
    if set(f['local_effects']) == {'capacity', 'data_locality'}:
        selected.append("complementary_moves")
    return {"selected": selected}
