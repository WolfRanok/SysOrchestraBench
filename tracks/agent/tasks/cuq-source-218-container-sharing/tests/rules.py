"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['architecture'] == 'monolith':
        selected.append("monolith_by_design")
    if f['optimization'] == 'joint' and f['share_containers']:
        selected.append("optimize_jointly")
    if all('cache' in chain for chain in f['call_graphs'].values()) and f['share_containers']:
        selected.append("multiplex_and_share")
    if set(f['delays']) == {'waiting','service','communication'}:
        selected.append("all_delay_components")
    return {"selected": selected}
