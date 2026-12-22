"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['terminal_only_protagonist_reward'] == 'confirmed':
        selected.append("only_terminal_protagonist_reward")
    if f['strict_boundary_and_zero_sum'] == 'confirmed':
        selected.append("strict_zero_sum_contract")
    if len(f['phases']) == 2 and f['repeat'] == 'until_convergence':
        selected.append("alternate_training")
    if f['observation_equivalence'] == 'confirmed':
        selected.append("identical_observations")
    return {"selected": selected}
