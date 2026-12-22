"""Validate one structured CUQ submission against the verifier's frozen scenario."""
import json
import sys
from pathlib import Path

from rules import expected_answers


def unique_object(pairs):
    """Reject duplicate JSON keys instead of silently discarding earlier values."""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def check_answer(path, expected):
    """Check exact case coverage and compare labels or unordered ID selections."""
    if not path.is_file() or path.is_symlink():
        raise ValueError("missing regular deliverable: /app/output/answer.json")
    with path.open("rb") as stream:
        payload = stream.read(16385)
    if len(payload) > 16384:
        raise ValueError("answer.json exceeds 16 KiB")
    answer = json.loads(payload.decode("utf-8"), object_pairs_hook=unique_object)
    if not isinstance(answer, dict) or answer.keys() != expected.keys():
        raise ValueError("answer must be an object with exactly the listed case IDs")
    for case, wanted in expected.items():
        submitted = answer[case]
        if isinstance(wanted, list):
            matches = (
                isinstance(submitted, list)
                and all(isinstance(value, str) for value in submitted)
                and len(submitted) == len(wanted)
                and set(submitted) == set(wanted)
            )
        else:
            matches = isinstance(submitted, str) and submitted == wanted
        if not matches:
            raise ValueError(f"wrong or invalid answer for {case}")


def main():
    """Exit with 1 for a rejected submission and leave infrastructure errors visible."""
    scenario_path = Path(__file__).with_name("scenario.json")
    expected = expected_answers(json.loads(scenario_path.read_text(encoding="utf-8")))
    try:
        check_answer(Path("/app/output/answer.json"), expected)
    except (ValueError, RecursionError) as error:
        print(f"reject: {error}", file=sys.stderr)
        return 1
    print(f"accepted: {len(expected)} cases")
    return 0


if __name__ == "__main__":
    try:
        status = main()
    except Exception:
        import traceback

        traceback.print_exc()
        status = 2
    sys.exit(status)
