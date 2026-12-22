"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['integration'] == 'propagation_policy' and f['choice'] == 'concentrate_or_spread':
        selected.append("auto_policy_choice")
    if f['cluster_affinities_as_rl_suggestions']:
        selected.append("rl_reads_affinity_hints")
    if f['controller_path'] == 'direct_cluster_api':
        selected.append("bypass_federation")
    if set(f['signals']) == {'resource_fragmentation', 'deployment_cost', 'inter_cluster_latency'}:
        selected.append("joint_cluster_signals")
    return {"selected": selected}
