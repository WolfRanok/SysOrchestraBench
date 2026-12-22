"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if f['chain_attention_unit'] == 'individual_service':
        selected.append("focus_individual_services")
    if f['final_chain_weights'] == 'learned' and f['chain_attention_unit'] == 'whole_meta_chain':
        selected.append("learned_chain_aggregation")
    if f['per_chain_attention'] == 'multi_head_average':
        selected.append("average_attention_heads")
    if f['pair_attention_input'] == 'final_embeddings':
        selected.append("score_final_embeddings")
    return {"selected": selected}
