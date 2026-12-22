"""Validate a capacity audit against the verifier's frozen scenario."""

import argparse
import json
from pathlib import Path


def expected_audit(scenario):
    """Recompute both plans and their realized costs using exact integers."""
    results = {}
    rate_per_instance = scenario["instance_capacity_req_per_hour"]
    audit_hours = scenario["audit_hours"]
    for plan_id, margin in scenario["safety_margin_req_per_hour_per_site"].items():
        target = scenario["forecast_req_per_hour"] + scenario["site_count"] * margin
        instances = (target + rate_per_instance - 1) // rate_per_instance
        capacity = instances * rate_per_instance
        unserved = max(0, scenario["observed_req_per_hour"] - capacity) * audit_hours
        new_instances = max(0, instances - scenario["existing_instances"])
        deployment = new_instances * scenario["deployment_cost_per_new_instance"]
        maintenance = instances * scenario["maintenance_cost_per_instance_hour"] * audit_hours
        penalty = unserved * scenario["penalty_cost_per_unserved_request"]
        results[plan_id] = {
            "target_rate_req_per_hour": target,
            "instances": instances,
            "capacity_req_per_hour": capacity,
            "unserved_requests": unserved,
            "deployment_cost": deployment,
            "maintenance_cost": maintenance,
            "penalty_cost": penalty,
            "total_cost": deployment + maintenance + penalty,
        }
    selected = min(results, key=lambda plan_id: results[plan_id]["total_cost"])
    return {"plans": results, "selected_plan": selected}


def unique_object(pairs):
    """Reject duplicate keys instead of silently accepting the last value."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("JSON object contains a duplicate key")
        result[key] = value
    return result


def require_fields(value, expected, label):
    """Require a JSON object with exactly the named fields."""
    if not isinstance(value, dict) or value.keys() != expected.keys():
        raise ValueError(f"{label} has incorrect fields")


def verify(scenario_path, report_path):
    """Raise a validation error if an artifact differs from the independent audit."""
    scenario = json.loads(scenario_path.read_text(encoding="utf-8"))
    expected = expected_audit(scenario)
    report = json.loads(report_path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    require_fields(report, expected, "audit")
    require_fields(report["plans"], expected["plans"], "plans")
    for plan_id, fields in expected["plans"].items():
        actual = report["plans"][plan_id]
        require_fields(actual, fields, plan_id)
        for field, expected_value in fields.items():
            if type(actual[field]) is not int or actual[field] != expected_value:
                raise ValueError(f"{plan_id}.{field} is incorrect")
    if report["selected_plan"] != expected["selected_plan"]:
        raise ValueError("selected_plan does not match the lower-cost plan")


def main():
    """Expose the same verifier to Harbor and local acceptance checks."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenario", type=Path)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        verify(args.scenario, args.report)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Audit rejected: {error}\n")
    print("Audit accepted.")


if __name__ == "__main__":
    main()
