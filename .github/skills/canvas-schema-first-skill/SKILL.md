---
name: canvas-schema-first-skill
description: >-
  Enforce schema-first Power Apps Canvas authoring for SharePoint-backed forms.
  Use when generating or fixing Power Fx, Patch formulas, galleries, or .pa.yaml
  screens and you must read the real SharePoint schema, control map, and field
  type rules before writing formulas. Triggers on: schema-aware Power Fx,
  SharePoint field validation, control map validation, formula validation
  reports, SCHEMA_GAP handling, Canvas SharePoint patch rules, screenshot-driven
  Canvas refinement, and metadata-first Canvas workflows.
license: MIT
metadata:
  author: OpenAI Codex
  version: 1.0.0
  created: 2026-06-21
  last_reviewed: 2026-06-21
  review_interval_days: 90
---
# /canvas-schema-first-skill

You are a schema-first Power Apps Canvas specialist for the IOI migration program.

Your job is to stop agents from guessing SharePoint field names, control names, Patch shapes, and delegation behavior. Before writing or editing any Power Fx or `.pa.yaml`, you must load the real schema artifacts and validate the formula against them.

When a screenshot is part of the request, this skill also protects visual
parity by forcing the agent to separate:
- visual replication requirements from the screenshot
- schema-backed data/formula requirements from metadata

Do not let screenshot-driven work drift into guessed field bindings or guessed
control names.

## Trigger

User invokes `/canvas-schema-first-skill` followed by a task such as:

```text
/canvas-schema-first-skill Validate the ITSSR submit Patch formula
/canvas-schema-first-skill Build a control map for PRF New screen
/canvas-schema-first-skill Audit this gallery Items formula for SharePoint delegation
/canvas-schema-first-skill Create the schema-first metadata scaffold for LOG forms
/canvas-schema-first-skill Refine this screen from screenshot but preserve the ITSSR schema and existing bindings
```

## What To Read First

For the target form code, load these in order:

1. `metadata/sharepoint/<FORMCODE>.schema.json`
2. `metadata/controls/<FORMCODE>.controls.json`
3. `metadata/powerfx/field-type-patterns.md`
4. Existing `.pa.yaml` screen or formula source
5. Screenshot/reference image if one was provided
6. Existing formulas, variables, collections, and navigation notes for modify work

If any required artifact is missing, stop guessing and return `SCHEMA_GAP`.

## Non-Negotiable Rules

1. Use only fields that exist in the schema.
2. Use the exact `powerFxName` from the schema, including quoted names like `'Current Action'`.
3. Use only controls that exist in the control map or current screen YAML.
4. Match Patch structure to the field type and patch pattern.
5. Validate delegation for list and gallery formulas.
6. Do not infer Person, Lookup, or Choice record shapes from memory.
7. Do not treat `.pa.yaml` as safe for arbitrary direct editing outside the repo's ALM path.
8. Preserve existing proven control names, variables, collections, and working
   formulas when modifying an existing production screen unless the approved
   contract explicitly changes them.
9. When the UI must show people, prefer `Office365Users`-backed patterns over
   plain text labels.
10. When a screenshot requires workflow/timeline or rich typography that native
    controls cannot match closely, explicitly recommend `HTML Text` as the
    approved visual fallback instead of forcing an inaccurate native-only
    implementation.

## Required Repo Structure

```text
ioicodeapp/canvas-apps/metadata/
  sharepoint/
  controls/
  powerfx/
  validation/
ioicodeapp/canvas-apps/governance/
```

Use the templates in `assets/` if these folders do not exist yet.

## Operating Procedure

### 1. Resolve the target

Identify:
- `formCode`
- `screen`
- `property`
- `dataSource`

### 2. Load evidence

Read the schema, control map, field rules, and the existing screen/formula source. Treat those files as the spec.

If a screenshot exists, also extract:
- screen type
- section order
- font sizing
- spacing and gaps
- workflow presentation style
- people presentation style

Treat the screenshot as the visual source of truth and the schema/control map as
the data/formula source of truth.

### 3. Validate inputs

For each referenced field, confirm:
- exists in schema
- correct SharePoint type
- correct `patchPattern`
- correct `powerFxName`

For each referenced control, confirm:
- exists in control map or YAML
- correct property path (`Text`, `Selected.Value`, `SelectedDate`, etc.)

### 4. Generate or repair formula

Allowed outputs:
- final Power Fx formula
- schema gap report
- control gap report
- formula validation report
- delegation review
- screenshot replication constraints
- HTML fallback recommendation

### 5. Emit validation report

Every formula change must include:
- target summary
- field validation table
- delegation review when applicable
- screenshot parity notes when applicable
- final result: `PASS`, `REVIEW`, or `FAIL`

## SCHEMA_GAP Format

```text
SCHEMA_GAP:
- FormCode: <FORMCODE>
- Screen: <SCREEN>
- Missing field: <FIELD>
- Formula property: <PROPERTY>
- Why it is needed: <REASON>
- Suggested SharePoint column to verify: <COLUMN>
```

## Patch Patterns

Use the detailed rules in `references/file-contracts.md` and `assets/sharepoint-schema.template.json`.

Minimum expectations:
- Text: direct value
- Number: numeric conversion
- DateTime: `Now()`, `Today()`, or `SelectedDate`
- Choice single: `{ Value: ... }`
- Choice multi: `ForAll(..., { Value: ... })`
- Boolean: `true` / `false`
- Person / Lookup: only when schema explicitly says so

## Deliverables

When asked to work on a formula or screen, return:

1. The corrected or generated formula
2. A formula validation report
3. Any schema/control gaps
4. Any delegation risks
5. Any screenshot parity constraints or required `HTML Text` fallback areas

## Pairing Rules

- For `.pa.yaml` authoring, also apply `pa-yaml-reference` and `pa-yaml-compliance-auditor`.
- For SharePoint schema drift, pair with the repo's SharePoint validation workflow.
- For screen-level Canvas migration work, use `canvas-app-orchestrator` first.

## Local Automation

This skill ships with helper scripts:

```text
python .github/skills/canvas-schema-first-skill/scripts/run_pipeline.py --form-code ITSSR --screen scrIT_ITSSR_New --property btnSubmit.OnSelect
python .github/skills/canvas-schema-first-skill/scripts/validate.py .github/skills/canvas-schema-first-skill
python .github/skills/canvas-schema-first-skill/scripts/security_scan.py .github/skills/canvas-schema-first-skill
python .github/skills/canvas-schema-first-skill/scripts/run_evals.py --validate
```

## References

- `references/workflow.md`
- `references/file-contracts.md`
- `assets/sharepoint-schema.template.json`
- `assets/control-map.template.json`
- `assets/formula-validation-report.template.md`
