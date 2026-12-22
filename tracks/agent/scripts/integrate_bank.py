"""Export pinned task packages and audit the integration manifest."""

import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tarfile
import tomllib

TRACK = Path(__file__).resolve().parents[1]
ROOT = TRACK.parents[1]
PREFIX = "tracks/agent/"
BASE = "bbbfb263ee07f5c1a19ca3adb6fbd685aca81f65"
MANIFEST = TRACK / "release-bank.json"
PINS = {"CUQ": "f8efd0f", "SAQ": "9c4d030", "TAQ": "f744e22"}
TREES = {}
SECRET = re.compile(
    rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    rb"github_pat_[a-zA-Z0-9_]{20,}|gh[pousr]_[a-zA-Z0-9]{30,}|"
    rb"sk-(?:proj-)?[a-zA-Z0-9_\-]{24,}|AKIA[A-Z0-9]{16}"
)
REQUIRED = {"instruction.md", "task.toml", "environment/Dockerfile", "environment/scenario.json",
            "solution/solve.sh", "tests/Dockerfile", "tests/scenario.json", "tests/test.sh"}
PACKAGE_FILE = re.compile(
    r"(?:\.gitattributes|instruction\.md|task\.toml|README\.md|(?:environment|tests)/Dockerfile|"
    r"(?:environment|tests)/scenario\.json|solution/(?:solve\.sh|audit\.json)|"
    r"tests/(?:test\.sh|(?:test_outputs|test_verify|verify|verify_audit|rules)\.py|fixtures/[a-zA-Z0-9_\-]+\.json))"
)


def git(*args):
    """Read a pinned Git object."""
    return subprocess.check_output(["git", *args], cwd=ROOT)


def blob(revision, path):
    """Read a pinned file without touching candidate worktrees."""
    return TREES[revision][path]


def files(revision, path):
    """List files stored in a pinned tree."""
    prefix = path.rstrip("/") + "/"
    return sorted(p for p in TREES[revision] if p.startswith(prefix))


def from_banks(kind, rev):
    """Normalize the CUQ and SAQ candidate ledgers."""
    names = ["task-bank.json"] if kind == "SAQ" else [
        p.removeprefix(PREFIX) for p in files(rev, PREFIX.rstrip("/"))
        if re.fullmatch(r"tracks/agent/task-bank-cuq-formal-batch-\d+\.json", p)
    ]
    for path in names:
        bank = json.loads(blob(rev, PREFIX + path))
        for item in bank["items"]:
            if item["origin"] != "adapted" or item["state"] != "complete":
                continue
            src = item["source"]
            data = item["acceptance"]
            if src["mapping_status"] != "verified" or data["status"] != "passed":
                raise ValueError(item["item_id"])
            yield {
                "id": item["item_id"], "source_id": src["static_id"], "type": kind,
                "difficulty": src["static_difficulty"], "source_revision": src["source_revision"],
                "directory": item["task_path"], "completeness": src.get("adaptation_completeness", "full"),
                "pairing": src["shared_criteria_status"], "criteria_scope": src.get("criteria_scope"),
                "verification": {"mode": data["mode"], "oracle": data["oracle_reward"],
                                 "negative": data["negative_cases"], "reference": data["evidence"],
                                 "verified_revision": data["verified_revision"],
                                 "harbor": data["harbor_status"]},
                "expected_frozen": item["frozen_inputs_sha256"],
            }


def taq(rev, source_revision):
    """Join formal TAQ configs with source reviews and recorded Docker outcomes."""
    reviews = {}
    for name in (p.removeprefix(PREFIX) for p in files(rev, PREFIX)
                 if re.fullmatch(r"tracks/agent/taq-batch-\d+\.md", p)):
        report = blob(rev, PREFIX + name).decode()
        notes = {int(x[0]): x[1].strip() for x in re.findall(
            r"^\|\s*(\d+)\s*\|\s*\d+\s*\|\s*(?:standard|advanced)\s*\|\s*\[[^\n]+?\]\([^\n]+?\)\s*\|([^\n]+)\|", report, re.M)}
        results = set(map(int, re.findall(r"^\|\s*(\d+)\s*\|\s*1\s*\|\s*0\s*\|\s*0\s*\|\s*0\s*\|", report, re.M)))
        if name == "taq-batch-02.md" and not results and "12 个 Oracle 奖励均为 1，36 个反例奖励均为 0" in report and len(notes) == 12:
            results = set(notes)
        if notes.keys() != results:
            raise ValueError(f"TAQ review/evidence mismatch {name}: {notes.keys() ^ results}")
        reviews.update({k: (name, v) for k, v in notes.items()})
    pilot = blob(rev, PREFIX + "taq-pilot.md").decode()
    if "Oracle 均得 1" not in pilot or "均得 0" not in pilot:
        raise ValueError("Missing TAQ pilot reward evidence")
    for sid in (6, 17):
        match = next(line for line in pilot.splitlines() if line.startswith(f"- `source_id={sid}`"))
        reviews[sid] = ("taq-pilot.md", match)
    for task_file in files(rev, PREFIX + "tasks"):
        if not task_file.endswith("/task.toml"):
            continue
        metadata = tomllib.loads(blob(rev, task_file).decode()).get("metadata", {})
        if metadata.get("source_type") != "TAQ" or metadata.get("formal_pair") is not True:
            continue
        sid = metadata["source_id"]
        evidence, note = reviews.pop(sid)
        scope = metadata.get("pairing_scope")
        if scope not in {None, "baseline_only", "restricted", "recomputed_full"}:
            raise ValueError(f"Unknown TAQ pairing scope: {sid} {scope}")
        directory = str(PurePosixPath(task_file).parent).removeprefix(PREFIX)
        yield {
            "id": PurePosixPath(directory).name, "source_id": sid, "type": "TAQ",
            "difficulty": metadata["source_difficulty"], "source_revision": source_revision,
            "directory": directory,
            "completeness": {"baseline_only": "baseline", "restricted": "partial",
                             "recomputed_full": "full"}.get(scope, "review_required"),
            "pairing": scope or "review_required", "criteria_scope": note,
            "verification": {"mode": "docker", "oracle": 1, "negative": [
                {"id": "documented-wrong-decision", "reward": 0},
                {"id": "documented-invalid-json", "reward": 0},
            ], "reference": evidence, "harbor": "pending"},
        }
    if reviews:
        raise ValueError(f"TAQ evidence without task: {reviews.keys()}")


def build(pins, private_source):
    """Return sanitized package bytes and a provenance-linked manifest."""
    raw = private_source.read_bytes()
    source_revision = "sha256:" + sha256(raw).hexdigest()
    rows = json.loads(raw)
    source = {x["source_id"]: x for x in rows}
    if len(rows) != 300 or len(source) != 300:
        raise ValueError("Expected 300 distinct formal source IDs")
    manifest = {"schema_version": 1, "base": BASE, "candidate_revisions": pins,
                "public_representatives": ["edge-ms-delay-sla"],
                "public_archive": ["broken-daily-revenue"], "items": []}
    packages = {}
    for kind, revision in pins.items():
        with tarfile.open(fileobj=BytesIO(git("-c", "core.autocrlf=false", "archive", revision, PREFIX.rstrip("/")))) as archive:
            members = archive.getmembers()
            if any(not (m.isfile() or m.isdir()) for m in members):
                raise ValueError(f"Unexpected nonregular file in {kind} candidate")
            TREES[revision] = {m.name: archive.extractfile(m).read() for m in members if m.isfile()}
        records = taq(revision, source_revision) if kind == "TAQ" else from_banks(kind, revision)
        for item in records:
            item["candidate_revision"] = revision
            row = source[item["source_id"]]
            if (row["type"].upper(), row["difficulty"], source_revision) != (
                item["type"], item["difficulty"], item["source_revision"]
            ):
                raise ValueError(f"Source metadata mismatch: {item['id']}")
            item["paper_id"] = row["paper_id"]
            reference = item["verification"]["reference"].split("#", 1)[0]
            evidence_blob = blob(revision, PREFIX + reference)
            item["verification"]["reference_sha256"] = sha256(evidence_blob).hexdigest()
            if item["pairing"] == "restricted" and not item["criteria_scope"]:
                item["criteria_scope"] = "Candidate CUQ ledger excludes this task from same-item pairing."
            path = PREFIX + item["directory"] + "/"
            package = {name.removeprefix(path): blob(revision, name) for name in files(revision, path)}
            if not REQUIRED <= package.keys() or any(not PACKAGE_FILE.fullmatch(name) for name in package):
                raise ValueError(f"Unexpected package paths: {item['id']} {package.keys()}")
            if any(SECRET.search(contents) for contents in package.values()):
                raise ValueError(f"Potential credential in task package: {item['id']}")
            item["package_sha256"] = {name: sha256(data).hexdigest() for name, data in sorted(package.items())}
            pinned = item.pop("expected_frozen", {})
            item["frozen_sha256"] = {}
            for name in ("environment/scenario.json", "tests/scenario.json"):
                digest = sha256(package[name]).hexdigest()
                if name in pinned and pinned[name] != digest:
                    raise ValueError(f"Frozen hash mismatch: {item['id']}")
                item["frozen_sha256"][name] = digest
            if len(set(item["frozen_sha256"].values())) != 1:
                raise ValueError(f"Independent scenario differs: {item['id']}")
            if any(path + name in packages for name in package):
                raise ValueError(f"Duplicate task path: {item['directory']}")
            packages.update({path + name: data for name, data in package.items()})
            manifest["items"].append(item)
    manifest["items"].sort(key=lambda item: item["source_id"])
    if len(manifest["items"]) != 300 or {i["source_id"] for i in manifest["items"]} != set(source):
        raise ValueError("The integration must contain exactly one task per formal source ID")
    return manifest, packages


def validate(manifest, root):
    """Validate source identity, scope, packages and acceptance before integration."""
    seen = set()
    directories = set()
    counts = Counter()
    for item in manifest["items"]:
        sid = item["source_id"]
        directory = item["directory"]
        if type(sid) is not int or sid in seen or directory in directories:
            raise ValueError(f"Duplicate or invalid identity: {sid}, {directory}")
        seen.add(sid)
        directories.add(directory)
        if not re.fullmatch(r"tasks/[a-z0-9-]+", directory) or PurePosixPath(directory).name != item["id"]:
            raise ValueError(directory)
        if item["type"] not in PINS or item["difficulty"] not in {"standard", "advanced"}:
            raise ValueError(item["id"])
        counts[item["type"], item["difficulty"]] += 1
        if counts[item["type"], item["difficulty"]] > 50:
            raise ValueError(f"Source stratum exceeds 50 tasks: {item['type']} {item['difficulty']}")
        if item["candidate_revision"] != manifest["candidate_revisions"][item["type"]] or (
            not re.fullmatch(r"sha256:[0-9a-f]{64}", item["source_revision"])
        ):
            raise ValueError(f"Invalid provenance: {sid}")
        if item["completeness"] not in {"full", "partial", "baseline", "review_required"} or item["pairing"] not in {
            "verified", "verified_subset", "restricted", "pending_adjudication", "review_required",
            "baseline_only", "recomputed_full"
        } or item["completeness"] == "partial" and item["pairing"] == "verified":
            raise ValueError(f"Invalid pairing scope: {sid}")
        checks = item["verification"]
        if checks["mode"] not in {"docker", "offline", "harbor"} or checks["oracle"] != 1 or (
            not checks["negative"] or any(n["reward"] != 0 for n in checks["negative"])
        ):
            raise ValueError(f"Incomplete validation: {sid}")
        rank = root / directory
        present = {p.relative_to(rank).as_posix() for p in rank.rglob("*") if p.is_file()}
        if not REQUIRED <= present or any(not PACKAGE_FILE.fullmatch(k) for k in present):
            raise ValueError(f"Invalid package: {directory}")
        if present != item["package_sha256"].keys() or any(
            sha256((rank / name).read_bytes()).hexdigest() != digest
            for name, digest in item["package_sha256"].items()
        ):
            raise ValueError(f"Package content drift: {directory}")
        config = tomllib.loads((rank / "task.toml").read_text(encoding="utf-8"))
        if config["verifier"]["environment_mode"] != "separate" or not config.get("artifacts"):
            raise ValueError(f"Invalid Harbor config: {directory}")
        for name, digest in item["frozen_sha256"].items():
            if sha256((rank / name).read_bytes()).hexdigest() != digest:
                raise ValueError(f"Invalid scenario hash: {directory}/{name}")
    retained = set(manifest["public_representatives"] + manifest["public_archive"])
    present = {p.name for p in (root / "tasks").iterdir() if p.is_dir()}
    if present != {PurePosixPath(p).name for p in directories} | retained:
        raise ValueError("Unregistered task directory or missing public task")
    if set(counts) != {(kind, level) for kind in PINS for level in ("standard", "advanced")} or set(counts.values()) != {50}:
        raise ValueError(f"Incomplete release strata: {counts}")
    return counts


def main():
    """Build or check the local integration branch."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("ingest", "check"))
    parser.add_argument("--source", type=Path, help="read-only formal export outside this worktree")
    for kind, revision in PINS.items():
        parser.add_argument(f"--{kind.lower()}", default=revision)
    args = parser.parse_args()
    if args.action == "ingest":
        if args.source is None or args.source.resolve().is_relative_to(ROOT):
            parser.error("ingest requires --source outside the integration checkout")
        pins = {kind: git("rev-parse", f"{getattr(args, kind.lower())}^{{commit}}").decode().strip() for kind in PINS}
        manifest, packages = build(pins, args.source)
        if MANIFEST.exists():
            previous = json.loads(MANIFEST.read_bytes())
            old = {i["directory"] for i in previous["items"]}
            new = {i["directory"] for i in manifest["items"]}
            if old - new:
                raise ValueError(f"Pinned update would drop tasks: {sorted(old - new)}")
        for name, data in packages.items():
            target = ROOT / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        validate(manifest, TRACK)
        MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    manifest = json.loads(MANIFEST.read_bytes())
    print(dict(sorted(validate(manifest, TRACK).items())))


if __name__ == "__main__":
    main()
