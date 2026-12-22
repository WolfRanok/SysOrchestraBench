"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['objective']=='spread_by_container_count':
        selected.append("spread_by_container_count")
    if f['normalizer']=='arrival_rate':
        selected.append("normalized_delay_score")
    if set(f['required_checks'])=={'compute','bandwidth','critical_path'} and not all(f['moves'][0].values()) and all(f['moves'][1].values()):
        selected.append("enforce_all_constraints")
    if f['score_components']==['adjacent_communication']:
        selected.append("ignore_service_response")
    return {"selected": selected}
