# AGENTS.md — canvas-schema-first-skill

## Purpose

`canvas-schema-first-skill` enforces schema-aware Power Fx and `.pa.yaml` authoring for SharePoint-backed Canvas Apps.

It exists to prevent:
- guessed SharePoint field names
- wrong Patch shapes for Choice, Person, Lookup, and DateTime columns
- mismatched Canvas control names
- delegation mistakes in list and gallery formulas
- drift between documentation and the real SharePoint schema
- screenshot-driven edits from breaking existing bindings or visual intent

## Activation Triggers

Use this skill when the task involves:
- SharePoint-backed Power Fx generation
- Patch formula repair
- Canvas App field validation
- schema-first metadata scaffolding
- formula validation reports
- SCHEMA_GAP handling
- control map creation or verification
- screenshot-driven Canvas refinement that must preserve schema accuracy

## Required Inputs

For a target form, load:

1. `metadata/sharepoint/<FORMCODE>.schema.json`
2. `metadata/controls/<FORMCODE>.controls.json`
3. `metadata/powerfx/field-type-patterns.md`
4. The current `.pa.yaml`, Power Fx formula, or screen reference

## Mandatory Behavior

1. Never guess missing fields or control names.
2. Use schema `powerFxName` exactly as stored.
3. Validate field type and patch pattern before producing formulas.
4. Emit `SCHEMA_GAP` when required metadata is absent.
5. Include a validation report with each formula output.
6. Preserve existing working bindings during screenshot-based improvements unless
   the approved plan explicitly changes them.

## Preferred Outputs

- formula
- validation report
- delegation review
- schema gap report
- control gap report

## Local Files

- Skill definition: `SKILL.md`
- Workflow reference: `references/workflow.md`
- File contract reference: `references/file-contracts.md`
- Templates: `assets/`
- Validation scripts: `scripts/`
- Eval spec: `evals/canvas-schema-first-skill.eval.md`

See `SKILL.md` for the full operating procedure.
