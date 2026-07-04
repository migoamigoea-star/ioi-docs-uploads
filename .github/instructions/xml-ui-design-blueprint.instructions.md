---
description: XML/DXL, TXT, PDF, SharePoint schema, TSX/code evidence, and .pa.yaml compliance rules for professional IOI UI design-system reports and per-form screen blueprints.
applyTo: "**/{XML_UI_DESIGN_MASTER_REPORT.md,UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md,*UI*BLUEPRINT*.md,*.pa.yaml,*.tsx,*.ts,*.xml,*.dxl,*.txt,*.pdf}"
---

# XML Source to UI Design Blueprint Instructions

Use these instructions when analyzing Domino XML/DXL, TXT, PDF, SharePoint schema, generated services/models, TSX/code, or Canvas `.pa.yaml` files to produce UI design-system reports, Canvas App screen blueprints, `.pa.yaml` screen contracts, or TSX screen blueprints.

## Source Hierarchy

- XML/DXL, TXT, and PDF are business logic and form-structure sources. They do not define the final professional UI.
- XML/DXL confirms form identity, fields, sections, actions, formulas, workflow/status clues, roles, and views.
- TXT confirms readable labels, section text, approval text, remarks, and instructions.
- PDF confirms visual order, labels, child table structure, signatures, approval areas, and whether a form appears workflow-based or notification-only.
- SharePoint schema defines persistence: list, child list, internal column name, field type, lookup/person/choice/date/text/multiline behavior, and system/editable/computed/read-only classification.
- TSX/code is reference only for current behavior: navigation, submit/update, approval buttons, role visibility, loading, error, and empty states.
- Screenshots and PDFs can guide visual wording, but final field names, labels,
  section names, workflow actions, and data bindings must follow the actual app
  contract and source evidence when they differ.

If evidence is missing or conflicting, do not invent the rule. Mark it as `Needs confirmation` and add it to the gap register.

## Required Outputs

When running the full workflow, create or update:

- `XML_UI_DESIGN_MASTER_REPORT.md`
- `XML_FORM_UI_INVENTORY.xlsx`
- `XML_UI_GAP_REGISTER.xlsx`
- `UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md`
- One per-form UI blueprint covering dashboard, view list, new form, detail, approval panel if confirmed, and admin/config if needed.
- For Canvas targets, a `.pa.yaml Code Compliance` section in every per-form blueprint and screen contract.

Every uncertainty must have a row in `XML_UI_GAP_REGISTER.xlsx`.

## UI Design Rules

- Apply the IOI professional UI design system consistently.
- Use Segoe UI, Arial, sans-serif.
- Use only approved font sizes, colors, spacing, borders, radii, and status badge colors from `UI_DESIGN_SYSTEM_AND_SCREEN_STANDARD.md` or the `xml-ui-design-blueprint` skill.
- Do not copy the old Domino layout directly as the final UI.
- Do not use random colors or font sizes.
- Do not copy screenshot text blindly into the final app when it conflicts with
  the real data model, naming convention, or workflow behavior.
- Include desktop, tablet, and mobile behavior.
- Include loading, empty, error, validation, and success states on every screen.

## Mandatory Containers

Controls must never sit directly on the screen. Every screen blueprint or `.pa.yaml` screen must use named containers:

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

Every field must be inside a `FieldContainer` with label, input, helper text, and validation message.

## Canvas .pa.yaml Code Compliance

When the target is Canvas App or the output may become `.pa.yaml`, combine the UI blueprint with `.pa.yaml` source-code compliance. Load `.github/skills/pa-yaml-reference/SKILL.md` before creating or editing actual `.pa.yaml` files.

Canvas `.pa.yaml` outputs must follow the active Source Code v3.0 shape:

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
          Children:
            - HeaderContainer:
                Control: GroupContainer
                Variant: AutoLayout
                Properties:
                  Height: =64
```

Compliance rules:

- Top-level node must be one of `App`, `Screens`, `ComponentDefinitions`, `DataSources`, or `EditorState`.
- Screen files must use `Screens:` with the screen name exactly once.
- Every control instance must have `Control:` and `Properties:`.
- Use `Children:` as an ordered YAML sequence; declaration order is z-order.
- Control names must be unique app-wide and descriptive enough to avoid collisions.
- Every Power Fx value must start with `=`.
- String constants must be formulas such as `Text: ="Submit"`.
- Use multiline block scalars for formulas containing `:`, `#`, long `Patch`, `IfError`, `With`, or multi-step `OnSelect` logic.
- Do not put `#` or `:` in single-line formulas; use multiline `|` blocks instead.
- Do not duplicate property names inside a control.
- Use `DataSources:` entries for SharePoint tables and Office 365 actions when the screen references them.
- Do not use the retired `.fx.yaml` / `As` syntax for new source.
- Do not add premium connectors, Dataverse, SQL, custom connectors, or HTTP premium actions.

Every Canvas per-form blueprint must include a `.pa.yaml Code Compliance` section with:

- Target screen file name.
- Top-level node shape.
- DataSources required.
- Control naming prefix.
- Formula compliance notes.
- Local structural validation checklist.
- Open compile/schema issues, or `None`.

## Workflow and Approval Rules

- Do not assume all forms require approval.
- Classify each form as `No approval`, `Notification only`, `Single-level approval`, `Multi-level approval`, or `Unknown workflow`.
- Do not add approval buttons unless workflow evidence confirms approval is required.
- Approval buttons must be visible only to authorized approvers.
- Requesters cannot approve their own requests unless source evidence confirms it.
- Reject and return actions must require remarks.
- Disabled actions must show the reason.

## Field Mapping Rules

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

Use people picker for person/email/approver/requester fields, lookup/dropdown for company and department, choice badge/dropdown for status, date picker for dates, toggle for yes/no, multiline text for remarks, attachment component for files, and child list gallery/table for repeating rows.

## Build Readiness

Classify each form:

- `Ready to Build`: fields, sections, SharePoint mapping, workflow, and UI blueprint are confirmed.
- `Partial Build`: fields mostly confirmed, with some workflow, choices, or mappings pending.
- `Needs Confirmation`: required fields, section logic, workflow, or SharePoint mapping is missing.
- `Blocked`: major source is missing, purpose is unclear, workflow cannot be determined, or critical field mapping is missing.

## Target-Specific Rules

- For Canvas App targets, use Canvas-native vertical/horizontal containers, Power Fx, SharePoint lists, Office 365 Users, Office 365 Outlook, and standard Power Automate connectors only.
- If a field on screen represents a real person identity such as requester,
  approver, reviewer, assigned to, checked by, verified by, prepared by, name,
  or email, prefer an `Office365Users`-backed pattern over plain static text
  whenever the connector is available.
- Use `Office365Outlook` for direct email send scenarios and Power Automate
  approvals for approval workflow execution.
- For calendar screens, room reservation screens, and meeting booking screens,
  prefer Power Automate backed by Outlook calendar actions for calendar reads,
  room discovery, meeting-time suggestions, and event creation.
- If additional standard connectors are truly required, document why they are
  necessary and keep the connector choice aligned to the business capability.
- For Canvas App targets, TSX must remain reference only; final output is Canvas-ready screens, formulas, mappings, and validation.
- For Canvas App targets, every screen blueprint must be `.pa.yaml`-ready and include code compliance notes before implementation begins.
- For TSX targets, use existing app components, route helpers, service wrappers, generated models, and design tokens.
- Do not add Dataverse, SQL, custom connectors, HTTP premium actions, or premium connectors unless the user explicitly changes the platform constraints.
