"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['locality_counteracts_transfer']:
        selected.append("locality_reduces_communication")
    if f['demand_changes'] and set(f['tunable']) == {'replica_count','routing'}:
        selected.append("adjust_counts_and_routes")
    if f['distributed_replicas_can_balance']:
        selected.append("distributed_replicas_can_help")
    if f['deployment'] == 'permanent_independent':
        selected.append("permanent_independent_placement")
    return {"selected": selected}
