"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['database_policy'] == 'share_by_data_class' and len(f['database_goals']) == 2:
        selected.append("share_by_class")
    if set(f['decisions']) == {'database_placement','service_deployment','request_routing'}:
        selected.append("joint_three_decisions")
    if f['metrics'] == ['feedback_latency']:
        selected.append("latency_only")
    if f['application'] == 'monolith':
        selected.append("monolith_primary")
    return {"selected": selected}
