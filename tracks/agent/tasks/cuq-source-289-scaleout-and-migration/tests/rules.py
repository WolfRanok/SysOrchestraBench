"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]
    partial_score = (f['before_delay'] - f['partial_delay']) * f['route_share'] / (f['free'] * f['operating_cost'])

    selected = []
    if f['first_action'] == 'add_then_seek_dependents':
        selected.append("fragment_then_seek_dependents")
    if set(f['migration_cost_terms']) == {'latency','operating','replication','delivery','creation'}:
        selected.append("evaluate_migration_net_cost")
    if f['migration_revenue'] <= 0 and f['free'] < f['want'] and f['fallback'] == 'partial_then_reassess':
        selected.append("partial_when_migration_unprofitable")
    if f['compare_partial_to_migration'] and partial_score > f['migration_revenue']:
        selected.append("partial_revenue_uses_free_cores")
    return {"selected": selected}
