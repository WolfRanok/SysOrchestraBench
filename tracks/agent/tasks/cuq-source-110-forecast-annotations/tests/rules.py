"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['history_backend'] == 'prometheus' and f['forecast_model'] == 'arima' and f['forecast_sink'] == 'deployment_annotations':
        selected.append("annotate_forecasts")
    if f['decision_maker'] == 'estimator':
        selected.append("estimator_scales_directly")
    if f['forecast_consumer'] == 'rl_observations' and set(f['evaluation']) == {'faster_learning', 'higher_reward'}:
        selected.append("forecast_in_observation")
    if f['universally_best_forecaster'] == 'lstm':
        selected.append("lstm_universally_best")
    return {"selected": selected}
