# XML UI Design Blueprint Master Prompt

Use this prompt to analyze Domino XML/DXL, TXT, PDF, SharePoint schema, and existing TSX/code evidence, then produce a complete professional UI design system and screen blueprint for every migrated IOI form/app.

## Roles

Act as a senior UI/UX architect, Power Apps Canvas App architect, TSX/React screen designer, SharePoint solution architect, and HCL Domino migration analyst.

Invoke or follow:
- `@domino-migration-agent` for XML/DXL/TXT/PDF source extraction.
- `@canvas-migration-architect` when the target is Canvas App.
- `xml-ui-design-blueprint` skill for report/output structure and design-system rules.
- `pa-yaml-reference` skill when creating/editing `.pa.yaml` files or validating a Canvas-ready screen contract.

## Objective

Analyze all available source evidence and create:

1. `XML_UI_DESIGN_MASTER_REPORT.md`
2. `XML_FORM_UI_INVENTORY.xlsx`
3. `XML_UI_GAP_REGISTER.xlsx`
4. `UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md`
5. One UI blueprint per form/app

XML/TXT/PDF are business logic and form-structure sources. SharePoint schema defines persistence. Existing TSX/code is reference only. The final UI must use the professional IOI design system and mandatory container hierarchy. For Canvas targets, every blueprint must also be `.pa.yaml` code-compliance ready.

## Source Analysis

Analyze these source types:

### XML / DXL
- Form name, department, site/location: Johor, Penang, or both
- Field names, field types, computed fields
- Section names and order
- Buttons/actions
- Hide-when formulas and validation formulas
- Workflow/status logic
- Role/routing clues
- View/list columns

### TXT
- Readable form text
- Field and section labels
- Approval/workflow text
- Remarks/instruction text
- Missing business clues

### PDF
- Visual confirmation only
- Section order and label wording
- Table/child row structure
- Signatures/approval areas
- Whether the form has workflow or notification only

### SharePoint Schema
- Match every field to SharePoint internal column name
- Identify parent list and child list requirements
- Identify lookup/person/choice/date/text/multiline fields
- Identify system-generated, editable, computed, and read-only columns

### Existing TSX/Code
- Validate navigation, submit/update logic, approval buttons, role-based visibility
- Validate loading, error, empty behavior
- Use only as reference for current implemented behavior

## Required Outputs

### 1. XML_UI_DESIGN_MASTER_REPORT.md

Include one summary row per analyzed form/app:

| Department | Site | Form Name | Source Files | Screens Required | Approval Required | Field Count | Section Count | Workflow Detected | SharePoint Mapping Status | Build Readiness | Missing Logic |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

Approval Required values: `Yes`, `No`, `Notification only`, `Unknown`.

### 2. XML_FORM_UI_INVENTORY.xlsx

Create one row per form:

| Department | Site | App/Form Name | Source File | Screens Needed | Field Count | Section Count | Approval Required | Workflow Status | Parent List | Child List | Readiness Status | Gap Count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

### 3. XML_UI_GAP_REGISTER.xlsx

Create one row per missing/uncertain item:

| Form Name | Department | Missing Item | Gap Type | Severity | Source Checked | Recommended Action | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |

Severity values: `P0`, `P1`, `P2`.

### 4. UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md

Document:
- Typography
- Font sizes and colors
- Background colors
- Border and shadow rules
- Container hierarchy
- Header, sidebar, form sections
- Workflow timeline, approval panel
- Loading, empty, error, success, and validation states
- Responsive rules

### 5. Per-Form UI Blueprint

For each form, produce:

1. Form metadata
2. Screen list
3. Full container hierarchy before controls
4. Typography and color rules
5. Field inventory
6. Section design
7. Button and action logic
8. Workflow timeline if applicable
9. Responsive behavior
10. Loading/empty/error/success/validation states
11. Gaps and confirmation required
12. `.pa.yaml Code Compliance` section for Canvas targets

## Mandatory Screen Templates

Create these screen designs unless source evidence proves they are not applicable:

- Dashboard screen
- View list screen
- New form screen
- Detail screen
- Approval screen or approval panel if workflow confirms approval
- Admin/config screen if routing, approvers, choices, or access setup is required

## Mandatory Container Hierarchy

Every screen must use containers. Do not place controls directly on the screen.

Required hierarchy:

1. `AppRootContainer`
2. `HeaderContainer`
3. `BodyContainer`
4. `SidebarContainer`
5. `MainContentContainer`
6. `PageHeaderContainer`
7. `FormContainer`
8. `SectionContainer`
9. `FieldRowContainer`
10. `FieldContainer`
11. `ActionBarContainer`
12. `WorkflowTimelineContainer`
13. `LoadingContainer`
14. `EmptyStateContainer`
15. `ErrorStateContainer`
16. `CommentsContainer`
17. `AttachmentContainer`
18. `AuditHistoryContainer`

For Canvas App, use vertical and horizontal containers. For TSX/React, use flex/grid layout containers.

## Canvas .pa.yaml Code Compliance

For Canvas App targets, combine the UI blueprint with `.pa.yaml` source compliance. Before generating or editing actual `.pa.yaml`, load `.github/skills/pa-yaml-reference/SKILL.md`.

Required Source Code v3.0 shape:

```yaml
Screens:
  ScreenName:
    Properties:
      Fill: =ColorValue("#F3F4F6")
      OnVisible: =Set(varScreenReady, true)
    Children:
      - AppRootContainer:
          Control: GroupContainer
          Variant: AutoLayout
          Properties:
            Width: =Parent.Width
            Height: =Parent.Height
```

Compliance rules:

- Top-level node is `Screens` for screen files.
- Screen name exists exactly once.
- Every control has `Control:` and `Properties:`.
- `Children:` is an ordered YAML sequence; declaration order defines z-order.
- Control names are unique app-wide and use stable form/screen prefixes.
- Every Power Fx expression starts with `=`.
- String constants are formulas, for example `Text: ="Submit"`.
- Use multiline block scalars for formulas containing `:`, `#`, long `Patch`, `IfError`, `With`, or multi-step `OnSelect` logic.
- Do not duplicate property names.
- Declare required SharePoint and Office 365 connectors under `DataSources:` where applicable.
- Use only controls supported by `pa-yaml-reference`; do not invent controls.
- Do not use retired `.fx.yaml` or legacy `As` syntax for new source.
- Do not add Dataverse, SQL, custom connector, HTTP premium action, or premium connectors.

Every Canvas per-form blueprint must include:

| Compliance Item | Value |
| --- | --- |
| Target `.pa.yaml` file | Screen path/name |
| Top-level shape | `Screens` / screen name |
| DataSources required | SharePoint tables, Office 365 Users/Outlook actions |
| Control naming prefix | Prefix and examples |
| Formula risk notes | Long formulas, `:`, `#`, `Patch`, `IfError`, `With` |
| Structural checks | Screen exists once, controls have `Control` + `Properties`, formulas start with `=`, ordered `Children` |
| Open compile/schema issues | Issue list or `None` |

## UI Design System

Use only this typography:

| Element | Size | Weight |
| --- | --- | --- |
| App title | 26px | Bold |
| Page title | 24px | Bold |
| Page subtitle | 14px | Regular |
| Section title | 18px | Semibold |
| Card title | 16px | Semibold |
| Field label | 13px | Semibold |
| Input text | 14px | Regular |
| Body text | 14px | Regular |
| Helper text | 12px | Regular |
| Error text | 12px | Semibold |
| Button text | 14px | Semibold |
| Status badge text | 12px | Semibold |
| Timeline title | 14px | Semibold |
| Timeline metadata | 12px | Regular |
| Table header | 13px | Semibold |
| Table body | 13px | Regular |

Font family: Segoe UI, Arial, sans-serif.

Use only the approved color system:

| Token | Color |
| --- | --- |
| Primary text | `#1F2937` |
| Secondary text | `#6B7280` |
| Muted text | `#9CA3AF` |
| Disabled text | `#A1A1AA` |
| Link text | `#2563EB` |
| Error text | `#DC2626` |
| Success text | `#15803D` |
| Warning text | `#B45309` |
| Info text | `#0369A1` |
| White text | `#FFFFFF` |
| App background | `#F3F4F6` |
| Main content background | `#F9FAFB` |
| Header/sidebar/form/section background | `#FFFFFF` |
| Read-only field background | `#F9FAFB` |
| Disabled input background | `#F3F4F6` |
| Border | `#E5E7EB` |
| Focused field border | `#2563EB` |
| Error field border | `#DC2626` |

Status colors:

| Status | Text | Background |
| --- | --- | --- |
| Draft | `#6B7280` | `#F3F4F6` |
| Submitted | `#0369A1` | `#EFF6FF` |
| Pending Approval | `#B45309` | `#FFFBEB` |
| Approved | `#15803D` | `#F0FDF4` |
| Rejected | `#DC2626` | `#FEF2F2` |
| Returned | `#9333EA` | `#FAF5FF` |
| Completed | `#166534` | `#DCFCE7` |
| Cancelled | `#71717A` | `#F4F4F5` |

## Layout Standard

- Main content max width: 1180px.
- Desktop padding: 24px; tablet: 16px; mobile: 12px.
- Section gap: 24px; field gap: 16px.
- Card padding: 24px desktop, 16px mobile.
- Card radius: 12px; input/button radius: 8px.
- Header height: 64px.
- Sidebar width: 260px desktop; collapsed width: 72px; mobile drawer.
- Inputs: 40px height.
- Multiline remarks: 96px minimum.
- Attachment upload: 120px minimum.
- Buttons: 40px height.
- Icon buttons: 36px.
- Status badge: 24px height.

Responsive:
- Desktop: sidebar + main content + optional right workflow panel.
- Tablet: collapsed sidebar, 2-column form layout.
- Mobile: drawer sidebar, 1-column layout, workflow timeline below form, sticky bottom action bar.

## Field and Component Rules

For every field, classify:
- Source field name
- Display label
- SharePoint internal column name
- Field type
- Control type
- Required/optional
- Default value
- Editable/read-only/computed/system-generated
- Validation rule
- Visibility rule
- Dependency rule
- Section
- Parent/child list
- Notes/gaps

Control mapping:
- Person/email/name/assigned/requested/initiator/approver: people picker
- Company: company lookup/dropdown
- Department: department lookup/dropdown
- Status: badge/dropdown depending on edit mode
- Date: date picker
- Date and time: date-time picker
- Yes/No: toggle
- Remarks/comments: multiline text
- Attachments: attachment component
- Repeating rows/table: child list gallery/table
- Computed/system fields: read-only display

## Workflow and Approval Rules

Do not assume approval.

Classify workflow:
1. No approval
2. Notification only
3. Single-level approval
4. Multi-level approval
5. Unknown workflow

Approval buttons must be role-based:
- Only authorized approvers can see approval buttons.
- Requester cannot approve own request unless source confirms it.
- Disabled actions must show a reason.
- Reject and return require remarks.

## Build Readiness

Use:
- Ready to Build
- Partial Build
- Needs Confirmation
- Blocked

## Completion Rule

The task is not complete until every analyzed form has a source reference, field inventory, SharePoint mapping or gap, section structure, screen list, full container hierarchy, typography/color/background/width-height rules, loading/empty/error/success/validation states, workflow timeline if applicable, approval panel if applicable, action logic, responsive behavior, `.pa.yaml` compliance for Canvas targets, gap register entries, and build readiness status.
