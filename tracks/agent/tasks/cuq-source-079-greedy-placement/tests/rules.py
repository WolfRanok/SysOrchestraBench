"""Recompute which proposals follow from the verifier's frozen model."""


def expected_answers(scenario):
    """Wrap supported proposal IDs in the submission schema."""
    return {"selected": supported_proposals(scenario["facts"])}


def supported_proposals(facts):
    """Apply this source item's decision criteria."""
    probe = facts["feasibility_probe"]
    comparison = facts["next_stage_probe"]
    return [
        option for option, predicate in {
            "force_colocation": not comparison["other_host_resources_ok"]
                                or comparison["same_host_prefix_ms"] < comparison["other_host_prefix_ms"],
            "reject_no_stable_host": not any(
                host["service_rps"] > probe["arrival_rps"] and host["cpu_memory_ok"]
                for host in probe["servers"]
            ),
            "local_commit": facts["selection_scope"] == "prefix" and not facts["revisit_prior_steps"],
            "queue_models_link": facts["network_delay_source"] == facts["queue_model"],
        }.items() if predicate
    ]
