"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if f['consolidated']['mean'] <= f['limit']:
        selected.append("cost_guarantees_success")
    if f['distributed']['mean'] < f['consolidated']['mean'] and f['distributed']['processors'] > f['consolidated']['processors']:
        selected.append("lower_latency_higher_cost")
    if f['distributed']['mean'] <= f['limit'] and f['distributed']['processors'] < f['consolidated']['processors']:
        selected.append("success_necessarily_cheaper")
    if f['distributed']['mean'] <= f['limit'] < f['consolidated']['mean'] and f['distributed']['processors'] > f['consolidated']['processors']:
        selected.append("resource_recovers_sla")
    return {"selected": selected}
