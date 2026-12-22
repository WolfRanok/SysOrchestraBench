"""Check the proposals against the verifier's frozen system model."""


def expected_answers(scenario):
    """Recompute the selected proposal IDs from frozen facts."""
    f = scenario["facts"]

    selected = []
    if f['solver_invoker'] == 'resource_monitor':
        selected.append("monitor_invokes_solver")
    if 'current_assignments' in f['redeploy_inputs']:
        selected.append("compare_current_and_proposed")
    if f['application_manager'] == 'simulate_latency':
        selected.append("manager_simulates_latency")
    if f['failed_host_telemetry'] == 'stale' and f['optimality_after_outage'] == 'always_suboptimal':
        selected.append("failure_guarantees_suboptimality")
    return {"selected": selected}
