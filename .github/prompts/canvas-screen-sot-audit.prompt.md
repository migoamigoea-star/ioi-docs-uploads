---
description: "Audit unpacked Canvas .pa.yaml screens against a canonical source-of-truth screen contract: validate screen existence, field inventory, control types, formulas, data sources, and workflow logic. Then auto-fix screens to match."
---

# Canvas Screen SOT Audit & Repair Workflow

Use this prompt when you need to audit existing Canvas App `.pa.yaml` screens (unpacked from `.msapp`) against a defined source of truth and fix them to match.

## Objective

Given a source-of-truth screen contract and a folder of unpacked Canvas screens, produce:

1. **Gap report** — what screens/fields/logic exist vs what the contract requires
2. **Fixed screens** — `.pa.yaml` files patched to match the contract
3. **Audit register update** — per-form status in the master audit register

## Required Inputs

| Input | Source | Purpose |
|-------|--------|---------|
| Screen contract | `docs/screen-contract-schema.md` + per-form JSON contract | Defines what MUST exist |
| Unpacked screens | `ioicodeapp/canvas-apps/{dept}-forms/Src/*.pa.yaml` | What actually exists |
| Screen requirement spec | `design/IOI-CANVAS-SCREEN-SPEC.md` | 🆕 **Mandatory** — 26-section spec: layout dimensions, typography, color system, container strategy, control properties, naming, HtmlViewer rules, and compliance gates. Audit must verify screens against this spec. |
| Source evidence | `mapping/field-mapping.csv`, `docs/forms/*-audit.md`, DXL reports | Ground truth for field types/logic |
| Existing data sources | `metadata/sharepoint/{FormCode}.schema.json` | SharePoint column definitions |

## Pipeline

### Stage 1: Load or Generate the Screen Contract

**Input**: Source evidence (field mapping, DXL, form specs)
**Output**: `audit/{FormCode}/screen-contract.json`

For each form being audited:

1. Read the source evidence:
   - `mapping/field-mapping.csv` — field-to-SP column mapping
   - `docs/forms/{FormCode}-audit.md` — current audit baseline (screen inventory + field registry)
   - `docs/forms/{FormCode}-spec.md` — requirements spec (if exists)
   - `docs/IT XML Workflow Logic Documentation NORMALISED.md` — workflow stage definitions
   - `metadata/sharepoint/{FormCode}.schema.json` — Canvas SharePoint column schemas

2. Generate a `screen-contract.json` following `docs/screen-contract-schema.md`:
   - Required screens: List, New, Detail (plus conditional: Approval, Dashboard, Admin)
   - Field inventory per screen: fieldId, label, dataType, controlType, spColumn, spTable
   - For each field: required, readOnly, defaultValue, visibility, validation, options
   - Workflow stages with stage-specific field visibility
   - Action buttons per stage
   - Search/filter/sort configs for List screens
   - Section organization for New/Detail screens

3. Save to: `audit/{FormCode}/screen-contract.json`

**Contract completeness gate**: Every field from `field-mapping.csv` with matching `FormCode` must appear in at least one screen section. Fields missing from all screens are flagged as `UNASSIGNED`.

### Stage 2: Discover Unpacked Screens

**Input**: Canvas app `Src/` folder
**Output**: `audit/{FormCode}/unpacked-inventory.json`

1. Scan all `.pa.yaml` files in `ioicodeapp/canvas-apps/{dept}-forms/Src/`
2. For each file, extract:
   - Screen name (from `Name` property in YAML)
   - All control names and types
   - All control properties: `Text`, `Items`, `Default`, `DisplayMode`, `Visible`, `OnSelect`, `Update`, `Valid`
   - Data source references (`@` bindings)
   - All variables and collections referenced
3. Match screens to forms by naming convention (`{screenNumber}_{Dept}{FormCode}_{ScreenType}`)
4. Save to: `audit/{FormCode}/unpacked-inventory.json`

### Stage 3: Run the Audit (Compare Contract vs Unpacked)

**Input**: screen-contract.json + unpacked-inventory.json
**Output**: `audit/{FormCode}/sot-audit-report.md`

Run the SOT audit engine. For each dimension, produce structured findings:

#### Dimension 1: Screen Existence
| Finding Type | Example |
|-------------|---------|
| ✅ PRESENT | `Screen EAF_List found at 123_IT_EAF_List.pa.yaml` |
| ❌ MISSING_SCREEN | `Required screen type 'New' not found for EAF` |
| ❌ EXTRA_SCREEN | `Screen EAF_OldDashboard.pa.yaml has no contract match` |
| ⚠️ WRONG_FILENAME | `Screen EAF_List found but filename 123_EAF_list.pa.yaml doesn't match contract pattern` |

#### Dimension 2: Field Presence Per Screen
| Finding Type | Example |
|-------------|---------|
| ✅ FIELD_PRESENT | `Field REQ_Company (Dropdown) present on New screen` |
| ❌ MISSING_FIELD | `Field REQ_DeptHead required on New screen but not found` |
| ⚠️ WRONG_CONTROL | `Field REQ_App uses TextInput but contract requires Dropdown` |
| ⚠️ EXTRA_FIELD | `Field OLD_Field present in YAML but not in contract` |

#### Dimension 3: Field Properties
| Finding Type | Example |
|-------------|---------|
| ⚠️ MISSING_REQUIRED | `Field REQ_Justification has no validation rule matching contract` |
| ⚠️ WRONG_DEFAULT | `Field REQ_DateSubmitted default is empty, contract requires Now()` |
| ⚠️ WRONG_VISIBILITY | `Field HOD_Status Visible=true always but contract requires stage-gating` |
| ⚠️ MISSING_SP_BINDING | `Field REQ_App has no Update property binding to eAFApplication` |

#### Dimension 4: Data Source Binding
| Finding Type | Example |
|-------------|---------|
| ✅ DS_BOUND | `MainDB_IT data source present on screen` |
| ❌ MISSING_DS | `Ext_Access data source required but not declared` |
| ⚠️ WRONG_LIST | `Screen binds to MainDB_IT_HR instead of MainDB_IT` |

#### Dimension 5: Workflow Logic
| Finding Type | Example |
|-------------|---------|
| ✅ WORKFLOW_OK | `Stage visibility gating matches contract for HOD stage` |
| ❌ MISSING_BUTTON | `Approve button missing from Detail screen` |
| ⚠️ WRONG_BUTTON_VISIBILITY | `Approve button visible to all, contract requires HOD role` |
| ❌ MISSING_TIMELINE | `Contract requires workflow timeline on Detail screen but not found` |

#### Dimension 6: Attachment/People Patterns
| Finding Type | Example |
|-------------|---------|
| ❌ MISSING_ATTACHMENT | `Contract requires attachment upload on New screen but Attachments control not found` |
| ⚠️ WRONG_PEOPLE | `Field REQ_Requestor uses TextInput instead of PeoplePicker (Office365Users)` |

#### Overall Score

```
EAF SOT Audit Score: 14/20

Screens:       4/4  ✅ (100%)
Fields:       28/31 ⚠️ (90%) — 3 missing controls
Properties:   25/31 ⚠️ (81%) — 6 property gaps
Data Sources:  3/3  ✅ (100%)
Workflow:      4/5  ⚠️ (80%) — 1 missing button
Attachments:   1/1  ✅ (100%)

Verdict: NEEDS_REPAIR — 11 issues found
```

### Stage 4: Repair Screens

**Input**: Audit report + unpacked `.pa.yaml` files
**Output**: Repaired `.pa.yaml` files

For each issue found, apply the appropriate fix:

#### Fix Patterns

| Issue | Fix |
|-------|-----|
| `MISSING_FIELD` | Add the control to the screen with contract-defined properties, formulas, and SP bindings. Follow the existing screen's section structure. |
| `WRONG_CONTROL` | Replace the control type while preserving the Name. Update all type-specific properties. |
| `MISSING_REQUIRED` | Add `Valid` property with contract validation rule; add `ErrorMessage` label. |
| `WRONG_VISIBILITY` | Set `Visible` property to the contract's visibility formula (e.g., `HOD_Status_Section.Visible = LookUp(ApprovalStages, Stage="hod").Status = "Pending"`) |
| `MISSING_SP_BINDING` | Add `Update` property on data-entry controls: `{spColumn: Self.Value}` pattern. |
| `MISSING_DS` | Add data source declaration to the screen's `DataSource` collection or App-level DataSources. |
| `MISSING_BUTTON` | Add action button with correct `OnSelect` formula, `Visible` role check, and `DisplayMode` guard. |
| `WRONG_PEOPLE` | Replace TextInput with Office 365 PeoplePicker pattern. |
| `MISSING_ATTACHMENT` | Add `Attachments` control bound to the form's attachment list. |

**Repair order** (dependency-aware):
1. Data sources (add missing DS declarations first)
2. Controls (add missing fields, fix control types)
3. Properties (fix visibility, validation, defaults)
4. Formulas (fix SP bindings, workflow logic)
5. Buttons (add/repair action buttons)
6. Layout (ensure section structure matches contract)

After each fix batch, validate the YAML:
- `pac canvas unpack` succeeds if re-packing
- No PA1001 (YAML syntax), PA2106 (version), PA2108 (property), PA2110 (duplicate) errors
- All control names follow `<ScreenCode>_<TypePrefix>_<Purpose>` convention

### Stage 5: Generate Audit Report & Update Register

**Input**: Repaired screens + audit findings
**Output**: `audit/{FormCode}/sot-audit-report.md`

```markdown
# SOT Audit Report — {FormCode}

> Run: 2026-07-02
> Target: {dept} Canvas App | Screens audited: {N}

## Summary

| Metric | Value |
|--------|-------|
| Contract version | 1.0.0 |
| Screens required | 3 |
| Screens found | 3 |
| Screens repaired | 2 |
| Fields audited | 31 |
| Fields fixed | 5 |
| Issues found | 11 |
| Issues fixed | 11 |
| Remaining issues | 0 |
| Score | 20/20 ✅ |

## Issues Found & Fixed

| # | Screen | Issue Type | Severity | Field | Fix |
|---|--------|-----------|----------|-------|-----|
| 1 | EAF_New | WRONG_CONTROL | 🔴 | REQ_App | Replaced TextInput with Dropdown |
| 2 | EAF_New | MISSING_SP_BINDING | 🔴 | REQ_App | Added Update: {eAFApplication: REQ_App_Input.Selected.Value} |
| 3 | EAF_New | MISSING_REQUIRED | 🟠 | REQ_DeptHead | Added validation formula |
| 4 | EAF_New | WRONG_PEOPLE | 🔴 | REQ_Requestor | Replaced TextInput with PeoplePicker |
| 5 | EAF_Detail | MISSING_BUTTON | 🔴 | btnApprove | Added Approve button with HOD role visibility |

## Verification

- [ ] All repaired screens pass `pac canvas pack`
- [ ] No PA1001/PA2106/PA2108/PA2110 errors
- [ ] PA YAML compliance auditor passes
- [ ] Naming conventions match `<ScreenCode>_<TypePrefix>_<Purpose>`
- [ ] All SP columns mapped in contracts match generated `.Schema.json`
```

Update the master audit register at `docs/form-audit-register.csv` with new SOT audit score and verdict.

## PA YAML Compliance Gate

After every repair, run the `pa-yaml-compliance-auditor` skill to validate:
- YAML structure (A)
- Screen property placement (B0)
- Control property renames (B1)
- HtmlViewer block scalars (B2)
- DataSource declarations (B3)
- Duplicate variables/controls (B4)
- Formula references (B6)
- Naming conventions (E)

Fix any compliance issues before declaring the screen repaired.

## Hard Rules

1. **Contract is law**. If a field is in the contract but missing from the screen, add it. Do not skip fields.
2. **Preserve working formulas**. If a formula differs from the contract but is proven correct in production, update the contract (not the screen) and log the discrepancy.
3. **One screen at a time**. Audit and repair one screen completely before moving to the next. No batching.
4. **No data loss**. Never delete a control or its properties without verifying it has no runtime dependency. If uncertain, flag as `NEEDS_HUMAN_REVIEW`.
5. **Cross-file consistency**. Apply the same fix pattern to all screens in the form (e.g., if `REQ_Company` is fixed on New, also fix it on Detail).
6. **Cross-form scanning**. When a systemic bug pattern is found in one form (e.g., wrong people picker, missing `.Value` on choices), scan ALL forms' unpacked screens for the same pattern.
7. **Log every change**. Every repair must be recorded in the audit report with before/after details.

## Agents & Skills

| Step | Agent/Skill |
|------|-------------|
| Stage 1: Contract generation | `@domino-migration-agent` or direct DXL + field-mapping analysis |
| Stage 2: Screen discovery | `audit_canvas_screens_vs_sot.py` (Python audit script) |
| Stage 3: Audit comparison | `audit_canvas_screens_vs_sot.py` (Python audit script) |
| Stage 4: Screen repair | `@canvas-app-screen-yaml-expert` + `pa-yaml-reference` skill |
| Stage 5: Compliance gate | `pa-yaml-compliance-auditor` skill |
| Stage 5: Report generation | `audit_canvas_screens_vs_sot.py --report` |

## Example Usage

```bash
# Run full audit for EAF form in IT Canvas app
python audit_canvas_screens_vs_sot.py ^
  --form-code EAF ^
  --contract docs/forms/screen-contracts/EAF.json ^
  --screens ioicodeapp/canvas-apps/it-forms/Src/ ^
  --output audit/EAF/ ^
  --repair

# Run audit only (no repair)
python audit_canvas_screens_vs_sot.py ^
  --form-code EAF ^
  --contract docs/forms/screen-contracts/EAF.json ^
  --screens ioicodeapp/canvas-apps/it-forms/Src/ ^
  --output audit/EAF/
```
