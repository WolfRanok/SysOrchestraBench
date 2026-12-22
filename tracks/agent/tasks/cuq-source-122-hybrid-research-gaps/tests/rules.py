"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['prior_gap'] == 'neglected_workflow_dependencies':
        selected.append("workflow_gap")
    if f['prior_network_problem'] == 'fully_solved':
        selected.append("network_already_solved")
    if f['model'] == 'multi_constraint_bqp' and len(f['agent_choices']) == 2 and len(f['objectives']) == 3:
        selected.append("multi_constraint_agents")
    if f['agent_choices'] == ['reinforce']:
        selected.append("reinforce_only")
    return {"selected": selected}
