"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if 'load_forecast' in f['twin_outputs'] and 'link_forecast' in f['twin_outputs']:
        selected.append("predict_resources")
    if f['proposed_beats_no_twin'] and not f['baseline_drl_forecasts'] and bool(f['twin_outputs']):
        selected.append("missing_foresight")
    if 'digital_twin' not in f['telemetry_path']:
        selected.append("direct_optimal_control")
    if f['baseline_greedy'] == 'forecast_global_conditions':
        selected.append("greedy_anticipates_workload")
    return {"selected": selected}
