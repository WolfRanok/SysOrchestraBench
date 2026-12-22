"""Rerun Oracle payloads and negative artifacts against integrated verifiers."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import runpy
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

from integrate_bank import MANIFEST, TRACK, validate


def execute(item, report):
    """Run the verifier against a temporary deliverable on the current host."""
    task = TRACK / item["directory"]
    tests = task / "tests"
    name = "verify_audit.py" if item["type"] == "TAQ" else "verify.py"
    verifier = tests / name
    sys.path.insert(0, str(tests))
    old_argv = sys.argv
    old_rules = sys.modules.pop("rules", None)
    try:
        sys.argv = [str(verifier), str(tests / "scenario.json"), str(report)]
        main = runpy.run_path(str(verifier))["main"]
        if item["type"] in {"CUQ", "TAQ"}:
            def sandbox_path(path):
                """Map the Linux deliverable location to this local fixture."""
                return report if str(path).startswith("/app/output/") else Path(path)
            main.__globals__["Path"] = sandbox_path
        try:
            return main() or 0
        except SystemExit as error:
            return error.code
    finally:
        sys.argv = old_argv
        sys.path.pop(0)
        sys.modules.pop("rules", None)
        if old_rules is not None:
            sys.modules["rules"] = old_rules


def answer(task, kind):
    """Extract the literal artifact installed by the candidate Oracle."""
    if kind != "CUQ":
        return (task / "solution/audit.json").read_bytes()
    shell = (task / "solution/solve.sh").read_text(encoding="utf-8")
    match = re.search(r"<<'JSON'\s*\n(.*?)\nJSON\s*$", shell, re.S)
    if not match:
        raise ValueError(f"Unsupported Oracle wrapper: {task}")
    return match.group(1).encode()


def main():
    """Verify the selected source IDs or the complete integration."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-id", type=int, action="append")
    parser.add_argument("--evidence", type=Path)
    args = parser.parse_args()
    bank = json.loads(MANIFEST.read_bytes())
    validate(bank, TRACK)
    items = [item for item in bank["items"] if not args.source_id or item["source_id"] in args.source_id]
    if args.source_id and len(items) != len(set(args.source_id)):
        parser.error("Unknown source ID")
    results = []
    start = perf_counter()
    with TemporaryDirectory(dir=TRACK) as folder:
        artifact = Path(folder) / "report.json"
        for index, item in enumerate(items, 1):
            sid = item["source_id"]
            start_task = perf_counter()
            print(f"[{index}/{len(items)}] {item['id']}", file=sys.stderr)
            artifact.write_bytes(answer(TRACK / item["directory"], item["type"]))
            oracle = execute(item, artifact)
            artifact.write_bytes(b'{"unrecognized":true}')
            wrong = execute(item, artifact)
            artifact.write_bytes(b"{")
            malformed = execute(item, artifact)
            artifact.unlink()
            missing = execute(item, artifact)
            if (oracle, wrong, malformed, missing) != (0, 1, 1, 1):
                raise RuntimeError(f"{sid}: unexpected verifier exits {(oracle, wrong, malformed, missing)}")
            results.append({"source_id": sid, "oracle_reward": 1, "wrong_schema_reward": 0,
                            "invalid_json_reward": 0, "missing_reward": 0,
                            "seconds": round(perf_counter() - start_task, 4)})
    summary = {"mode": "offline_frozen_verifier", "seconds": round(perf_counter() - start, 3),
               "counts": Counter(i["type"] for i in items), "items": results}
    if args.evidence:
        args.evidence.write_text(json.dumps(summary, indent=2)+"\n", encoding="utf-8", newline="\n")
    print(f"{len(results)} integrated verifiers passed four checks")


if __name__ == "__main__":
    main()
