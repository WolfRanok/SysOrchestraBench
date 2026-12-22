"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['coupling'] == 'sequential_data_dependencies':
        selected.append("data_dependencies")
    if set(f['existing_examples'].values()) == {'separate_modules'}:
        selected.append("separate_platform_modules")
    if set(f['analysis']) == {'queue_network','explicit_constraints'}:
        selected.append("queue_and_constraints")
    if 'application_qos' in f['request_requirements']:
        selected.append("varying_qos")
    return {"selected": selected}
