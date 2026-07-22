"""校验 tracks/qa 样例题是否符合 schema。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# 允许直接 python -m 时找到仓库根 env
_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from env import QA_SAMPLE, SCHEMA_TASK  # noqa: E402


def _load_schema() -> dict:
    return json.loads(SCHEMA_TASK.read_text(encoding="utf-8"))


def iter_sample_tasks() -> list[Path]:
    """收集 sample 下全部 JSON 题目文件。"""
    if not QA_SAMPLE.is_dir():
        return []
    return sorted(QA_SAMPLE.rglob("*.json"))


def validate_file(path: Path, schema: dict) -> list[str]:
    """返回该文件的错误列表；空列表表示通过。"""
    try:
        import jsonschema
    except ImportError as exc:  # pragma: no cover
        raise SystemExit(
            "需要 jsonschema：pip install jsonschema"
        ) from exc

    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"{path}: JSON 解析失败: {exc}"]

    validator = jsonschema.Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
        loc = ".".join(str(p) for p in err.path) or "<root>"
        errors.append(f"{path.name}: {loc}: {err.message}")
    return errors


def main() -> int:
    schema = _load_schema()
    files = iter_sample_tasks()
    if not files:
        print(f"未找到样例题: {QA_SAMPLE}")
        return 1

    all_errors: list[str] = []
    for path in files:
        all_errors.extend(validate_file(path, schema))

    if all_errors:
        print("校验失败:")
        for line in all_errors:
            print(f"  - {line}")
        return 1

    print(f"OK: {len(files)} sample task(s) validate against {SCHEMA_TASK.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
