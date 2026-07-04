---
name: 'formbuilder'
description: 'Build normalized schema-driven FormBuilder screens for IOI Domino → M365 migration. Consumes NORMALISED xlsx workbooks and generates Index, List, New, Details, Action Panel, Workflow Timeline, and Admin Config TSX screens. Use when asked to: build a form, generate screens, create a department form, scaffold CRUD pages, implement workflow screens, or generate from normalized data.'
applyTo: '**/*.tsx, **/*.ts, src/pages/**/forms/**'
---

# FormBuilder Skill — Normalised Schema-Driven Screen Generation

## Overview

Generates consistent Power Apps Code App / React TSX screens from **normalized workbook data** (`.xlsx`). Bridges the gap between Domino form analysis and production UI by consuming structured field/schema/workflow definitions.

## Input Workbooks

| Workbook | Location Source | Content |
|----------|----------------|---------|
| `{Dept}_XML_Workflow_Logic_Data_NORMALISED.xlsx` | `source/normalised/` | Workflow stages, transitions, action rules, role mappings |
| `{Dept}_FORMS_EXACT_SCHEMA_CLONE_NORMALISED.xlsx` | `source/normalised/` | Field definitions with normalized names, Domino source mapping |

## Screen Generation Pipeline

### Step 1 — Parse Input Data
Read the normalized workbooks to extract:
- **FormRegistry** entries (one per Domino form)
- **FieldRegistry** entries (all fields for each form)
- **WorkflowMatrix** entries (stage definitions per form)
- **ActionRules** entries (action → transition mappings)
- **VisibilityRules**, **RoleMapping**, **WorkflowHistory**, **AttachmentRegistry**

### Step 2 — Audit Existing Codebase
Before generating any code:
- [ ] Check `src/generated/hooks/` for existing SharePoint hooks
- [ ] Check `src/generated/services/` for generated services
- [ ] Check `src/config/departments.ts` for existing FormDefinition entries
- [ ] Check `src/lib/screen-builder/screen-builder-types.ts` for type definitions
- [ ] Check `src/components/shared/` for reusable components (DatabaseTable, DetailModal, PeoplePicker, etc.)
- [ ] Check `src/routes/{dept}-routes.tsx` for existing route definitions

### Step 3 — Generate Index / Router Screen
**File**: `src/pages/{dept}/forms/index.tsx`

```
Purpose: Form-type selector with module cards
Renders: Module cards from config → each card links to list view
Data: getDepartmentModules(), FormRegistry
Features: Search, category filter, form counts, recent submissions
```

**Implementation pattern**: Mirror `GenericDepartmentHomePage` but drive from normalized FormRegistry data instead of inferred metadata.

```tsx
// Template structure:
export default function DeptFormsIndexPage() {
  // 1. Get department modules from config
  // 2. Group FormRegistry entries by module
  // 3. Render search + filter bar
  // 4. Render module cards with form links and counts
  // 5. Loading / empty / error states
}
```

### Step 4 — Generate List View Screen
**File**: `src/pages/{dept}/forms/{formCode}/index.tsx`

```
Purpose: Sortable, searchable data table
Data: useMainDB{Dept}() hook, WorkflowMatrix for status badges
Features: Search input, column sort, status badge, pagination, detail slide-over
```

**Column mapping rules**:
- `id` / `Title` → always first column
- Fields with `DisplayOrder` < 100 → list columns
- `WorkflowStatus` → rendered as `<Badge>` with stage-appropriate color
- `Initiator`, `AssignedPIC` → render as user chips
- `Created` / `Modified` → date column

### Step 5 — Generate New Form Screen
**File**: `src/pages/{dept}/forms/{formCode}/new.tsx`

```
Purpose: Create submission with dynamic field rendering
Data: FieldRegistry for form, VisibilityRules
Renders: Sectioned form with field-type-specific controls
Features: Client+server validation, draft save, submit action
```

**Field type → Component mapping**:

| FieldRegistry.FieldType | ScreenFieldType | Component |
|---|---|---|
| `text` | `text` | `<Input>` |
| `textarea` | `textarea` | `<Textarea>` |
| `select` | `select` | `<Select>` / `<SelectMulti>` |
| `date` | `date` | `<Input type="date">` or `<Calendar>` |
| `datetime` | `datetime` | `<DateTimePicker>` |
| `number` | `number` | `<Input type="number">` |
| `boolean` | `boolean` | `<Switch>` |
| `email` | `email` | `<Input type="email">` |
| `phone` | `phone` | `<Input type="tel">` |
| `people` | `people` | `<PeoplePicker>` |
| `company` | `select` | Company lookup from config |
| `department` | `select` | Department lookup from config |
| `attachment` | `attachment` | `<FileUpload>` |
| `rich-text` | `textarea` | `<RichTextEditor>` |
| `section-break` | `section-break` | Section divider |
| `repeating-group` | `repeating-group` | `<ChildList>` / `<RepeatingGroup>` |

**Validation rules**:
- `Required === true` → field is mandatory
- `MaxLength > 0` → character limit enforcement
- `ShowWhen` condition → dynamic visibility
- `ActionRules.ValidationFields` → action-specific validation

### Step 6 — Generate Detail Form Screen
**File**: `src/pages/{dept}/forms/{formCode}/detail.tsx`

```
Purpose: Read-only detail view with action panel
Data: SharePoint item + computed fields from FieldRegistry
Renders: Sectioned field display, WorkflowTimeline, ActionPanel
Features: Field groups, computed field display, linked records
```

**Implementation**:
1. Load record by ID from SharePoint hook
2. Group fields by `SectionName` from FieldRegistry
3. Render each section as a `<Card>` with field values
4. Render `WorkflowTimeline` inline (see Step 7)
5. Render `ActionPanel` sidebar/bottom (see Step 8)
6. Handle loading / not-found / error states

**Read-only computed fields**: Fields with `ReadOnly === true` or `ComputedFormula !== null` are rendered as text, not inputs. Preserve Domino formula as a comment.

### Step 7 — Generate Workflow Timeline
**File**: Inline component or `src/components/shared/workflow-timeline.tsx`

```
Purpose: Chronological workflow history
Data: WorkflowHistory child list (filtered by RecordID)
Renders: Vertical timeline with stage nodes
```

**Implementation pattern**:
```tsx
interface TimelineEntry {
  stage: string;
  action: string;
  actionBy: string;
  actionDate: string;
  comments?: string;
  status: 'completed' | 'current' | 'pending';
}

export function WorkflowTimeline({ entries }: { entries: TimelineEntry[] }) {
  // Render vertical timeline with icons per stage
  // Active stage highlighted, future stages grayed
  // Each entry shows: action, user, date, comments
}
```

**Behavior**:
- Stages from `WorkflowMatrix` sorted by `StageOrder`
- Completed stages: green checkmark
- Current stage: blue dot with pulse animation
- Pending stages: gray circle
- Click on a stage node → show action details

### Step 8 — Generate Action Panel
**File**: Inline component or `src/components/shared/action-panel.tsx`

```
Purpose: Stage-transition action buttons
Data: ActionRules filtered by WorkflowStage
Renders: Action buttons with validation
```

**Implementation pattern**:
```tsx
interface ActionButton {
  label: string;
  actionName: string;
  variant: 'default' | 'destructive' | 'outline' | 'secondary';
  requiresComment: boolean;
  requiresValidation: boolean;
}

export function ActionPanel({
  currentStage,
  userRole,
  recordId,
  onAction,
}: ActionPanelProps) {
  // 1. Look up ActionRules for current stage
  // 2. Filter by user role
  // 3. Render action buttons
  // 4. Pre-action: validate fields, require comments, confirm
  // 5. Post-action: call API, update history, notify
}
```

**Action → Button style mapping**:
| ActionName | Variant | Icon |
|---|---|---|
| `Submit` | `default` | `Send` |
| `Approve` | `default` (green) | `CheckCircle` |
| `Reject` | `destructive` | `XCircle` |
| `Return` | `outline` (amber) | `Undo` |
| `Acknowledge` | `secondary` | `FileCheck` |
| `Forward` | `outline` | `ArrowRight` |
| `Complete` | `default` (blue) | `CheckSquare` |
| `Cancel` | `ghost` | `X` |

### Step 9 — Generate Admin Config Screen
**File**: `src/pages/{dept}/admin.tsx`

```
Purpose: Department admin configuration
Data: RoleMapping, WorkflowMatrix, FieldRegistry
Features: Stage editor, role assignment, field config overrides
```

**Tabs**:
1. **Stages** — View/edit WorkflowMatrix entries for each form
2. **Roles** — Map RoleMapping entries to SharePoint groups/users
3. **Fields** — FieldRegistry visibility and required overrides
4. **Notifications** — Configure NotifyTargets per action

## Normalized Name Resolution

When mapping from Domino field names to normalized names, use this priority:

```
1. FieldRegistry.NormalizedFieldName (from workbook) — TRUTH
2. Normalized Term Mapping table (in agent definition)
3. inferFieldType() heuristic (screen-builder-service.ts fallback)
```

Always preserve `FieldRegistry.DominoFieldName` in a comment above the field:
```tsx
{/* Domino: {DominoFieldName} → {NormalizedFieldName} */}
<Input id={normalizedName} label={field.label} />
```

## Component Architecture

```
src/pages/{dept}/
├── forms/
│   ├── index.tsx                    ← Index / Router
│   └── {formCode}/
│       ├── index.tsx                ← List View
│       ├── new.tsx                  ← New Form
│       ├── detail.tsx               ← Details + Timeline + Actions
│       └── components/
│           ├── {FormCode}Fields.tsx  ← Field group renderer
│           └── {FormCode}Actions.tsx ← Action buttons
├── admin.tsx                        ← Admin Config
└── index.tsx                        ← Department Home
```

## Strict Build Checklist

Before finishing any form generation, verify:

### Data Integrity
- [ ] Every field maps to an original Domino field via FieldRegistry.DominoFieldName
- [ ] Every action maps to a WorkflowMatrix stage transition
- [ ] Required fields match ActionRules.ValidationFields
- [ ] People-like fields (Names/Authors/Readers) use People Picker
- [ ] Company/Department fields use lookup controls (not free text)
- [ ] Computed fields are read-only with source formula preserved

### Workflow Correctness
- [ ] WorkflowStage is the single source of truth for state
- [ ] Display status is never used as action logic
- [ ] Each action button validates: current stage, user role, required fields
- [ ] Workflow history is written for ALL actions
- [ ] Notification targets are resolved per ActionRules.NotifyTargets

### Code Quality
- [ ] No `any` types or unsafe type casts
- [ ] Loading, empty, and error states for every data-fetching component
- [ ] Reuses existing shared components where possible
- [ ] Follows existing route pattern in `src/routes/{dept}-routes.tsx`
- [ ] TypeScript compiles clean (`npx tsc --noEmit`)

### Testing
- [ ] Visibility rule tests
- [ ] Required field validation tests
- [ ] Action guard tests (wrong stage/role blocked)
- [ ] SharePoint payload mapping tests
