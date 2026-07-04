# canvas-schema-first-skill

Project-local skill for schema-first Power Apps Canvas authoring in SharePoint-backed IOI apps.

## What it does

- forces agents to read SharePoint schema metadata before writing Power Fx
- validates control references against a control map
- standardizes Patch patterns for SharePoint field types
- emits formula validation reports and `SCHEMA_GAP` outputs

## Install

This repo already supports project-local skills under `.github/skills/`.

To copy the skill elsewhere:

```bash
./install.sh
```

## Validate

```bash
python scripts/validate.py .
python scripts/security_scan.py .
python scripts/check_pipeline.py .
python scripts/run_evals.py --validate
```

## Run the helper pipeline

```bash
python scripts/run_pipeline.py --form-code ITSSR --screen scrIT_ITSSR_New --property btnSubmit.OnSelect
```
