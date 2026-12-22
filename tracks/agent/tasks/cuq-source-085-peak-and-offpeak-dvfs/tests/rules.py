"""Verify the proposals against the frozen system assumptions."""


def expected_answers(scenario):
    """Derive the accepted selections from the verifier's own inputs."""
    f = scenario["facts"]

    selected = []
    if 'placement' in f['offpeak_controls']:
        selected.append("redeploy_offpeak")
    if f['peak_and_offpeak_stability'] == 'rho_strictly_less_than_one':
        selected.append("strict_stability_both_phases")
    if f['peak_mode'] == 'dynamic_joint_energy_delay':
        selected.append("live_peak_controller")
    if f['offpeak_placement'] == 'reuse_peak' and set(f['offpeak_controls']) == {'frequency','routing'}:
        selected.append("reuse_layout")
    return {"selected": selected}
