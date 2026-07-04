---
name: xml-ui-design-blueprint
description: Analyze Domino XML/DXL, TXT, PDF, SharePoint schema, existing TSX/code evidence, and Canvas .pa.yaml compliance requirements to produce professional UI design-system reports and screen blueprints for every migrated IOI form/app. Use when creating XML_UI_DESIGN_MASTER_REPORT.md, XML_FORM_UI_INVENTORY.xlsx, XML_UI_GAP_REGISTER.xlsx, UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md, per-form Canvas/TSX screen blueprints, or .pa.yaml-ready screen contracts.
user-invocable: true
---

# XML Source to UI Design Blueprint

Use this skill when the task is to analyze Domino source evidence and produce a complete UI design system and screen blueprint for migrated forms/apps.

The source files define business content and behavior. They do not define the final professional UI. Apply the IOI UI design system consistently, and never invent missing business logic.

## Required Evidence

Analyze all available source classes before marking a form ready:

| Source | Use |
| --- | --- |
| XML / DXL | Form name, department, site, fields, field types, sections, section order, actions, hide-when formulas, validation formulas, computed fields, workflow/status logic, role/routing clues, views/list columns |
| TXT | Readable form text, labels, section labels, approval/workflow text, remarks/instructions, missing business clues |
| PDF | Visual confirmation of section order, label wording, repeating rows/tables, signature/approval areas, workflow vs notification-only behavior |
| SharePoint schema | Internal column names, parent/child lists, lookup/person/choice/date/text/multiline fields, editable vs computed/system fields |
| TSX/code | Current implemented behavior only: navigation, submit/update, approval buttons, role visibility, loading/error/empty states |

Evidence priority:
1. Live/current SharePoint schema and generated models/services for persistence mapping.
2. XML/DXL for source business fields and formulas.
3. PDF/TXT for visual/label/section confirmation.
4. Existing TSX/code for current implementation behavior.
5. User-confirmed rules.

If evidence conflicts, document the conflict. If evidence is missing, mark the item as `Needs confirmation`.

## Strict Rules

- Do not invent missing business logic.
- Do not assume every form has approval.
- Do not create approval buttons unless source confirms approval is required.
- Do not treat XML/TXT/PDF layout as the final UI.
- Do not continue TSX as the final artifact when the target is Canvas App.
- Use TSX only as reference for Canvas App migration.
- If a field on screen represents a real person identity such as name, email,
  requester, submitted by, assigned to, reviewer, approver, manager, or HOD,
  prefer an `Office365Users`-backed pattern when available.
- Use `Office365Outlook` for direct email delivery patterns.
- If the target platform is Canvas App, the generated blueprint must conform to `design/IOI-CANVAS-SCREEN-SPEC.md` (26-section mandatory spec). The blueprint's layout dimensions, typography, color tokens, container hierarchy, naming, and `.pa.yaml` compliance rules must match Sections 2–6, 11, and 13.
- Use Power Automate approval actions as the default approval execution pattern.
- Do not place controls directly on a screen; every control must be inside a named container.
- Do not omit loading, empty, error, validation, and success states.
- Do not omit responsive behavior.
- Do not use random typography, spacing, colors, borders, or shadows.
- Use `Needs confirmation` for unconfirmed workflow, validation, routing, choice values, required fields, section visibility, SharePoint columns, or approval actors.

## Required Reports

Create or update these outputs:

1. `XML_UI_DESIGN_MASTER_REPORT.md`
   - Summary of all analyzed forms/apps
   - Department, site, form name, source files
   - Screens required
   - Approval required: Yes / No / Notification only / Unknown
   - Field count, section count
   - Workflow detected
   - SharePoint mapping status
   - Build readiness
   - Missing logic

2. `XML_FORM_UI_INVENTORY.xlsx`
   - One row per form
   - Department, site, app/form name, source file
   - Screens needed, field count, section count
   - Approval required, workflow status
   - Parent list, child list
   - Readiness status, gap count

3. `XML_UI_GAP_REGISTER.xlsx`
   - Form name, department
   - Missing item, gap type
   - Severity: P0 / P1 / P2
   - Source checked
   - Recommended action
   - Status

4. `UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md`
   - Typography, colors, backgrounds, borders, shadows
   - Container hierarchy
   - Header, sidebar, form sections
   - Workflow timeline, approval panel
   - Loading, empty, error, success, validation states
   - Responsive rules

5. One UI blueprint per form
   - Dashboard, view list, new form, detail, approval panel if confirmed, admin/config if needed
   - Full container hierarchy before controls
   - Field layout, validation, action logic, workflow timeline, responsive behavior, gaps
   - `.pa.yaml Code Compliance` section for Canvas targets

## Build Readiness

Classify each form:

| Status | Meaning |
| --- | --- |
| Ready to Build | Fields, sections, SharePoint mapping, workflow, and UI blueprint are confirmed |
| Partial Build | Fields mostly confirmed; some workflow, choices, or mappings need placeholders |
| Needs Confirmation | Approval logic, required fields, section logic, or SharePoint mapping is missing |
| Blocked | Major source is missing, form purpose is unclear, workflow cannot be determined, or critical field mapping is missing |

## Mandatory Container Hierarchy

Every screen blueprint must list this hierarchy before controls:

1. `AppRootContainer`
2. `HeaderContainer`
3. `BodyContainer`
4. `SidebarContainer`
5. `MainContentContainer`
6. `PageHeaderContainer`
7. `FormContainer`
8. `SectionContainer` instances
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

Container rules:
- Every major UI block must have its own named container.
- Every field must be inside a `FieldContainer` with label, input, helper text, and validation message.
- Use vertical and horizontal containers for Canvas Apps.
- Use flex/grid layout containers for TSX/React.
- Use scrolling only on the intended content container.
- Keep approval, timeline, comments, attachments, loading, empty, error, and action controls in their own containers.

## Canvas `.pa.yaml` Code Compliance

For Canvas App targets, the UI blueprint and screen contract must be `.pa.yaml`-ready. Load `.github/skills/pa-yaml-reference/SKILL.md` before creating or editing real `.pa.yaml` files.

Use the active Source Code v3.0 shape:

```yaml
Screens:
  scrExample:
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
          Children:
            - HeaderContainer:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Height: =64
```

Compliance checklist:

- Top-level node is `Screens` for screen files.
- The screen name exists exactly once.
- Every control has `Control:` and `Properties:`.
- `Children:` is an ordered YAML sequence; order defines z-order.
- Control names are unique app-wide and use a stable prefix for the form/screen.
- Every Power Fx expression starts with `=`.
- String constants are formulas, for example `Text: ="Submit"`.
- Use multiline block scalar formulas for `Patch`, `IfError`, `With`, long `OnSelect`, or any formula containing `:` or `#`.
- Do not duplicate property names in a control.
- Data sources are declared in `DataSources:` when the screen/app references SharePoint or Office 365 connectors.
- Use modern/classic control names supported by the `pa-yaml-reference` skill; do not invent controls.
- Do not use retired `.fx.yaml` / legacy `As` syntax for new source.
- Do not add Dataverse, SQL, custom connector, HTTP premium action, or premium connector dependencies.

Every Canvas per-form blueprint must include:

| Item | Required Content |
| --- | --- |
| Target YAML file | Intended `.pa.yaml` screen path/name |
| Screen shape | Top-level node and screen name |
| DataSources | SharePoint tables and Office 365 actions required |
| Naming prefix | Control-name prefix for app-wide uniqueness |
| Formula risks | `:`, `#`, long formulas, `Patch`, `IfError`, `With`, `Navigate`, `Notify` |
| Validation checklist | Structural checks to run before handoff |
| Open issues | Compile/schema/source gaps, or `None` |

## UI Design System

Typography:
- Font family: Segoe UI; fallback Arial, sans-serif.
- App title: 26px bold.
- Page title: 24px bold.
- Page subtitle: 14px regular.
- Section title: 18px semibold.
- Card title: 16px semibold.
- Field label: 13px semibold.
- Input/body text: 14px regular.
- Helper text: 12px regular.
- Error text: 12px semibold.
- Button text: 14px semibold.
- Status badge: 12px semibold.
- Table header/body: 13px semibold/regular.

Colors:
- Primary text `#1F2937`, secondary `#6B7280`, muted `#9CA3AF`, disabled `#A1A1AA`.
- Link `#2563EB`, error `#DC2626`, success `#15803D`, warning `#B45309`, info `#0369A1`, white `#FFFFFF`.
- App background `#F3F4F6`, main content `#F9FAFB`, header/sidebar/form/section `#FFFFFF`.
- Read-only field `#F9FAFB`, disabled input `#F3F4F6`.
- Border `#E5E7EB`, focused border `#2563EB`, error border `#DC2626`.
- Card radius 12px, input/button radius 8px, subtle shadow only.

Status badges:
- Draft: text `#6B7280`, background `#F3F4F6`
- Submitted: text `#0369A1`, background `#EFF6FF`
- Pending Approval: text `#B45309`, background `#FFFBEB`
- Approved: text `#15803D`, background `#F0FDF4`
- Rejected: text `#DC2626`, background `#FEF2F2`
- Returned: text `#9333EA`, background `#FAF5FF`
- Completed: text `#166534`, background `#DCFCE7`
- Cancelled: text `#71717A`, background `#F4F4F5`

Layout:
- Main content max width: 1180px.
- Desktop padding: 24px; tablet: 16px; mobile: 12px.
- Section gap: 24px; field gap: 16px.
- Header height: 64px.
- Sidebar desktop width: 260px; collapsed width: 72px; mobile drawer.
- Text/dropdown/date/people/number inputs: 40px height.
- Multiline remarks: 96px minimum.
- Attachment upload area: 120px minimum.
- Primary/secondary buttons: 40px height.
- Icon buttons: 36px.
- Status badge: 24px height.

Responsive:
- Desktop: sidebar + main content + optional right workflow panel.
- Tablet: collapsible sidebar and 2-column form layout.
- Mobile: drawer sidebar and 1-column form layout.
- Workflow timeline moves below the form on mobile.
- Action bar becomes sticky bottom on mobile.

## Field Classification

For every field, record:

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
- Person/email/name/assigned/requested/initiator/approver: people picker.
- Company: company lookup/dropdown.
- Department: department lookup/dropdown.
- Status: badge or dropdown depending on edit mode.
- Date: date picker.
- Date and time: date-time picker.
- Yes/No: toggle.
- Remarks/comments: multiline text.
- Attachments: attachment component.
- Repeating rows/tables: child list gallery/table.
- Computed/system fields: read-only display.

Connector mapping:
- Person identity, profile, manager, photo, search: `Office365Users`
- Direct app email send: `Office365Outlook`
- Approval workflow execution: Power Automate with Approvals actions
- Additional standard connectors: only when the business capability requires
  them and the blueprint documents the reason

## Workflow Classification

Classify each form:

1. No approval
2. Notification only
3. Single-level approval
4. Multi-level approval
5. Unknown workflow

Workflow timeline must show status sequence, current approver, action date, remarks, notification requirement, and final state.

Approval action rules:
- Only authorized approvers see approval buttons.
- Requester cannot approve their own request unless source confirms it.
- Disabled actions must show the reason.
- Reject and return must require remarks.

## Per-Form Blueprint Template

Use this structure for every form:

1. Form metadata: form name, department, site, source files, purpose, readiness.
2. Screen list.
3. Container hierarchy.
4. Typography and color rules.
5. Field inventory.
6. Section design.
7. Button and action logic.
8. Workflow timeline.
9. Responsive behavior.
10. Loading, empty, error, validation, and success states.
11. `.pa.yaml Code Compliance` for Canvas targets.
12. Gaps and confirmation required.

## Completion Criteria

The work is complete only when every analyzed form has:

- Confirmed source references.
- Field inventory.
- SharePoint column mapping or a logged mapping gap.
- Section structure.
- Screen list.
- Full container hierarchy.
- Typography, color, background, width/height rules.
- Loading, empty, error, validation, and success states.
- Workflow timeline if applicable.
- Approval panel only if applicable.
- Action button logic.
- Responsive behavior.
- `.pa.yaml` code compliance section for every Canvas target screen.
- Gap register entry for every uncertainty.
- Build readiness status.
