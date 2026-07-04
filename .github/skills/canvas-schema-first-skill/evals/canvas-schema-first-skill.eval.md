# Eval Spec — canvas-schema-first-skill

## Binary Checks

```json
[
  {
    "name": "skill-structure-present",
    "type": "command",
    "command": "python scripts/validate.py ."
  },
  {
    "name": "security-scan-clean",
    "type": "command",
    "command": "python scripts/security_scan.py ."
  },
  {
    "name": "pipeline-check-clean",
    "type": "command",
    "command": "python scripts/check_pipeline.py ."
  }
]
```

## Golden Cases

1. Given a schema file with `'Current Action'`, the skill must preserve the quoted `powerFxName` in generated formula output.
2. Given a missing schema file, the skill must emit `SCHEMA_GAP` instead of inventing a field name.
3. Given a Choice field mapped to a ComboBox control, the skill must recommend `{ Value: ... }` instead of plain text.
