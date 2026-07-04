---
name: 'formbuilder-master'
description: 'Master prompt for the FormBuilder pipeline: generates normalized schema-driven screens from NORMALISED xlsx workbooks. Chains schema analysis → form generation → spec → refinement → implementation plan.'
---

# FormBuilder Master Prompt

## Pipeline Stages

This master prompt chains **5 stages** to produce production-ready screens from normalized workbook data.

```
⏺ Stage 1: Parse Normalized Workbooks  →  @formbuilder-agent
⏺ Stage 2: Generate Form Screens       →  FormBuilder skill
⏺ Stage 3: Write Specification          →  @specification
⏺ Stage 4: Refine with AC/NFRs         →  @refine-issue
⏺ Stage 5: Create Implementation Plan  →  @implementation-plan
```

## How To Use

### Full pipeline (complete form):
```
@formbuilder-master I need to build the ITSSR form from the normalized IT workbooks
```

### Selective stage (e.g. just regenerate screens after schema change):
```
@formbuilder-agent regenerate the ITSSR detail screen - the WorkflowMatrix was updated
```

## Input Checklist

Before starting, verify these inputs exist:

- [ ] `{Dept}_XML_Workflow_Logic_Data_NORMALISED.xlsx` in `source/normalised/`
- [ ] `{Dept}_FORMS_EXACT_SCHEMA_CLONE_NORMALISED.xlsx` in `source/normalised/`
- [ ] FormCode identified (e.g. `ITSSR`, `EAF`, `CAR`)
- [ ] Department code identified (e.g. `IT`, `HR`, `STR`)
- [ ] Target SharePoint list confirmed (e.g. `MainDB_IT`)

## Stage 1 — Parse Normalized Workbooks

**Actor**: @domino-migration-agent or @formbuilder-agent

Read the normalized xlsx workbooks for the target department and extract:

1. **FormRegistry rows** — All form definitions for the department
2. **FieldRegistry rows** — All fields for the target form code
3. **WorkflowMatrix rows** — All stages for the target form
4. **ActionRules rows** — All actions and transitions
5. **VisibilityRules rows** — Show/hide conditions
6. **RoleMapping rows** — Role assignments
7. **AttachmentRegistry rows** — File attachment configs

Output a structured data summary like:
```json
{
  "formCode": "ITSSR",
  "fields": 24,
  "stages": 4,
  "actions": 7,
  "roles": ["Initiator", "HOD", "IT Support", "IT Manager"],
  "visibilityRules": 5,
  "attachmentFields": 2
}
```

## Stage 2 — Generate Form Screens

**Actor**: @formbuilder-agent with formbuilder skill

Use the FormBuilder skill rules to generate:

| Screen | Route | Generate? |
|--------|-------|-----------|
| Index / Router | `/{dept}/forms` | Yes (or update existing) |
| List View | `/{dept}/forms/{formCode}` | Yes |
| New Form | `/{dept}/forms/{formCode}/new` | Yes |
| Details Form | `/{dept}/forms/{formCode}/{id}` | Yes |
| Action Panel | (inline in Detail) | Yes |
| Workflow Timeline | (inline in Detail) | Yes |
| Admin Config | `/{dept}/admin` | If not exists |

### Output files to create:

| File | Action |
|------|--------|
| `src/pages/{dept}/forms/{formCode}/new.tsx` | Create |
| `src/pages/{dept}/forms/{formCode}/index.tsx` | Create |
| `src/pages/{dept}/forms/{formCode}/detail.tsx` | Create |
| `src/pages/{dept}/forms/{formCode}/components/{FormCode}Fields.tsx` | Create |
| `src/pages/{dept}/forms/{formCode}/components/{FormCode}Actions.tsx` | Create |
| `src/routes/{dept}-routes.tsx` | Update (add route entries) |
| `__tests__/pages/{dept}/forms/{formCode}/` | Create test files |

## Stage 3 — Write Specification

**Actor**: @specification

Generate a specification document at `docs/forms/{formCode}-spec.md` that captures:
- Field mapping (Domino → Normalized → SharePoint)
- Workflow stage diagram
- Action → transition matrix
- Role/permission matrix
- Validation rules per action
- Notification rules

## Stage 4 — Refine with Acceptance Criteria

**Actor**: @refine-issue

Add to the spec:
- Acceptance Criteria for each screen
- Technical Considerations (loading, error, empty states)
- Edge Cases (field overflow, concurrent edits, missing references)
- Non-Functional Requirements (performance, accessibility, offline)

## Stage 5 — Create Implementation Plan

**Actor**: @implementation-plan

Generate `plan/{formCode}-implementation-plan.md` with:
- Task breakdown ordered by dependency
- Files to create/modify per task
- Estimated complexity (S/M/L/XL)
- Dependencies between tasks
- Test strategy

## Quick Reference

### Route Registration Pattern

Add to `src/routes/{dept}-routes.tsx`:
```tsx
// {FormName}
const {FormCode}NewFormPage = lazy(() => import('@/pages/{dept}/forms/{formCode}/new'));
const {FormCode}DatabaseView = lazy(() => import('@/pages/{dept}/forms/{formCode}/index'));
const {FormCode}DetailPage = lazy(() => import('@/pages/{dept}/forms/{formCode}/detail'));

// In route element:
<Route path="forms/{formCode}" element={<{FormCode}DatabaseView />} />
<Route path="forms/{formCode}/new" element={<{FormCode}NewFormPage />} />
<Route path="forms/{formCode}/:id" element={<{FormCode}DetailPage />} />
```

### Default Generated File Template

```tsx
// =============================================================================
// {FormName} — {ScreenType}
// Generated by FormBuilder from normalized workbook data
// Source: {Dept}_FORMS_EXACT_SCHEMA_CLONE_NORMALISED.xlsx
// FormCode: {FormCode}
// =============================================================================
// Domino DB: {DominoDB}
// Domino Form: {DominoForm}
// =============================================================================
```

## Exit Criteria

The pipeline is complete when:

- [ ] All 7 screen types are generated and render without errors
- [ ] TypeScript compiles clean (`npx tsc --noEmit`)
- [ ] Existing tests pass (`npm test`)
- [ ] Routes are registered and navigable
- [ ] Workflow actions are mapped to stage transitions
- [ ] People pickers, company/department lookups use correct controls
- [ ] Validation errors display correctly
- [ ] Spec document is written and refined
- [ ] Implementation plan is ready for sprint planning
