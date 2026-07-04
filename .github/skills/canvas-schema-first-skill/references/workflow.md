# Schema-First Workflow

## Goal

Generate or repair Canvas formulas or powerFX only after reading the real SharePoint schema
and control mapping, from canocial soures. if you couldnt find any. then start PNP pipeline and get thes chema from sharepoint directly.while preserving screenshot-driven visual intent when a
reference image exists.

## Steps

1. Resolve `formCode`, `screen`, and target property.
2. Read `metadata/sharepoint/<FORMCODE>.schema.json`.
3. Read `metadata/controls/<FORMCODE>.controls.json`.
4. Read `metadata/powerfx/field-type-patterns.md`.
5. Read the existing `.pa.yaml` or formula source.
6. Read the screenshot/reference image if one exists.
7. Validate every field reference.
8. Validate every control reference.
9. validate every field logic referenca,
10. validate every section beha
viot11.
   - section order
   - font sizing
   - workflow display style
   - people display style
   - likely `HTML Text` fallback areas
1.  Generate or repair the formula.
13. Produce a validation report.
14. Record any `SCHEMA_GAP` items instead of guessing.

## Decision Rules

- Missing schema file: stop and emit `SCHEMA_GAP`.
- Missing control map: stop and emit `SCHEMA_GAP` unless the task is to create the map.
- Field exists but type is ambiguous: mark `REVIEW`.
- Formula uses non-delegable logic for SharePoint: mark `REVIEW` or `FAIL` based on risk.
- Existing production bindings that already work should be preserved unless the
  approved plan explicitly changes them.
- If screenshot parity requires richer workflow/timeline typography than native
  controls can support, recommend `HTML Text`.
- If the screen is intended to show people identity/profile data, recommend an
  `Office365Users`-backed pattern.

## Recommended Save Locations

- `ioicodeapp/canvas-apps/metadata/sharepoint/`
- `ioicodeapp/canvas-apps/metadata/controls/`
- `ioicodeapp/canvas-apps/metadata/powerfx/`
- `ioicodeapp/canvas-apps/metadata/validation/`
- `ioicodeapp/canvas-apps/governance/`
