# QA track samples

Public micro-samples for schema and CUQ smoke tests. Not the full paper set.

```bash
# from repo root
pip install jsonschema
$env:PYTHONPATH="src"   # PowerShell
python -m sysorchestra.validate_samples
python -m sysorchestra.cuq_eval tracks/qa/data/sample/cuq
```
