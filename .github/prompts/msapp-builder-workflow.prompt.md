---
name: MSAPP Builder Workflow
description: |
  Thin entry point for creating or editing a Power Apps .msapp file from .pa.yaml
  source files. Defers to the canonical pipeline and rule documents instead of
  duplicating their steps, so the three documents can't drift out of sync.
  Use when: creating standalone .msapp files, building canvas app packages,
  or shipping deployable canvas app artifacts from VS Code.
---

# MSAPP Builder — Entry Point

This is a pointer, not a duplicate workflow. The step-by-step pipeline and the hard
validation rules live in two other documents — follow those, not a copy of them here:

1. **Hard rules (read first)** — [`.github/instructions/msapp-builder.instructions.md`](../instructions/msapp-builder.instructions.md)
   File format, prohibited patterns, required templates, YAML indentation, `DataSources:` placement
   (`App.pa.yaml` only — never a screen file), and the troubleshooting reference for PA1001/PA2106/PA2110/FormatException.

2. **Pipeline steps (execute this)** — [`.github/workflows/msapp-build-pipeline.md`](../workflows/msapp-build-pipeline.md)
   The full build/validate/pack/verify sequence, the GitHub Actions CI job, and the Quality Gate checklist.

3. **Deep reference (consult as needed)** — [`.github/skills/pa-yaml-compliance-auditor/SKILL.md`](../skills/pa-yaml-compliance-auditor/SKILL.md) and [`.github/skills/msapp-builder/SKILL.md`](../skills/msapp-builder/SKILL.md)
   Full `.pa.yaml` schema, control property compliance (including modern-control property renames), and `.msapp` internal structure.

**If you find yourself about to restate a rule, a checklist item, or a CI step here — stop and edit the canonical document instead.** Two documents disagreeing about the same rule (e.g. where `DataSources:` belongs) is the failure mode this file exists to prevent.
