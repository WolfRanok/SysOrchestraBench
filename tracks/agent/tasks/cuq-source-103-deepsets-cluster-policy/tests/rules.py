"""Verify the proposals against the frozen model assumptions."""


def expected_answers(scenario):
    """Apply the independent decision predicates for the four proposals."""
    f = scenario["facts"]

    selected = []
    if dict(zip(f['input'], f['actor'])) == dict(zip(f['permuted'], f['permuted_actor'])) and f['actor'] != f['permuted_actor']:
        selected.append("actor_equivariant")
    if len(set(f['critic'])) == 1:
        selected.append("critic_invariant")
    if f['actor_output'] == 'scalar' and f['actor'] == f['permuted_actor']:
        selected.append("both_fixed_invariant")
    if f['pooling'] == 'actor_final':
        selected.append("actor_final_pool")
    return {"selected": selected}
