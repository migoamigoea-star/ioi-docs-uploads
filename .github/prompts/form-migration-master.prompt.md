# Form Migration Master Prompt — End-to-End Execution

**Goal**: Production-ready form migrated from Domino to M365 — fully analyzed, specified, planned, provisioned, registered, and verified.

---

## Quick Reference: Phase Commands

| Phase | Command | Handoff |
|-------|---------|---------|
| 1 | `Phase 1 → @domino-migration-agent analyze [form-code]` | `spec/{form-name}-fields-inventory.md` |
| 2 | `Phase 2 → @specification` | `spec/{form-name}-migration-spec.md` |
| 3 | `Phase 3 → @refine-issue` | Updated spec with AC/NFR |
| 4 | `Phase 4 → @implementation-plan` | `plan/{form-name}-plan.md` |
| 5 | `Phase 5 → @provision-sharepoint` | Provisioned list + config |
| 6 | `Phase 6 → @quality-playbook` | Audit result |

---

## Phase 1: Form Analysis

```
Phase 1 → @domino-migration-agent analyze [FORM_CODE] from source/dxl/[FOLDER]/[FILE].xml — extract:

1. Form metadata:
   - Form name, code, database name, replica ID
   - Document count, database size
   - Department, site, confidence level
   - Purpose and business context

2. Field inventory:
   - Field name (Domino internal name)
   - Label
   - Type (Text/Keyword/DateTime/Names/RichText/Number)
   - Kind (Editable/Computed/ComputedWhenComposed/System)
   - Required? (Yes/No/Conditional)
   - Validation rules
   - Default value
   - Max length (if applicable)
   - Allowed values (if Keyword)
   - Section/block

3. Section inventory:
   - Section name
   - Purpose
   - Visibility logic (CA state / role)
   - Editable by whom

4. Workflow analysis:
   - CA states (all possible values)
   - Status transitions
   - Editor1..EditorN author field formulas
   - Button definitions (labels, visibility, action, required fields)

5. Agents:
   - Agent name
   - Type (Scheduled/Enabled/Background)
   - Purpose
   - Schedule (if scheduled)

6. Views:
   - View name
   - Selection formula
   - Purpose

7. Security:
   - ACL entries
   - Reader field formula
   - Author field formula

8. Data dependencies:
   - @DbLookup sources (PeopleNames.nsf, views)
   - Subforms used
   - Parent/child relationships

9. Cross-site:
   - Johor equivalent (if exists)
   - Differences between sites

Output: spec/{form-code}-fields-inventory.md
```

**Hand off**: Field inventory at `spec/{form-code}-fields-inventory.md`.

---

## Phase 2: Specification

```
Phase 2 → @specification generate form migration spec from Phase 1 output:

1. Form Summary
   - Form name, code, department, site
   - Purpose
   - Document count

2. Field Mapping Table
   ┌─────────────────┬─────────────────┬─────────────────┬─────────────────┬─────────────────┐
   │ Domino Field    │ SharePoint      │ Data Type       │ Required        │ Notes           │
   │ (Internal)      │ Column Name     │                 │                 │                 │
   ├─────────────────┼─────────────────┼─────────────────┼─────────────────┼─────────────────┤
   │ [field_name]    │ [ColumnName]    │ Text/Choice/    │ Yes/No/         │ Mapping notes   │
   │                 │                 │ Person/Date/    │ Conditional     │                 │
   │                 │                 │ Number/Currency │                 │                 │
   │                 │                 │ Multiple lines  │                 │                 │
   │                 │                 │ Yes/No          │                 │                 │
   └─────────────────┴─────────────────┴─────────────────┴─────────────────┴─────────────────┘

3. Choice Column Definitions
   - Column name → list of allowed values

4. CRUD Operations
   - Create: Who can create, what triggers creation
   - Read: Who can view, visibility rules
   - Update: Who can edit, stage-based edit rules
   - Delete: Who can delete/archive

5. Validation Rules
   - Field-level validation rules (with error messages)

6. Workflow Definition
   - Status transitions table
   - Button → Status Change mapping
   - Notification triggers

7. List Schema
   - List name, description
   - Site URL, Content Type (if applicable)

8. Power App Considerations
   - Screens needed
   - Form sections
   - Conditional visibility logic

Output: spec/{form-code}-migration-spec.md
```

**Hand off**: `spec/{form-code}-migration-spec.md`.

---

## Phase 3: Refine Spec

```
Phase 3 → @refine-issue refine the form migration spec:

1. Acceptance Criteria:
   [ ] All fields migrated with correct data types
   [ ] All validation rules implemented
   [ ] All status transitions work
   [ ] All notifications sent
   [ ] All security rules enforced
   [ ] All views functional

2. Technical Considerations:
   - Choice field limits (200 values max — confirm count)
   - List view thresholds (>5000 items requires indexing)
   - Person/Group field limits
   - Rich text field storage
   - Attachment size limits
   - Nested approval complexity

3. Edge Cases:
   - What happens when [field] is empty?
   - What happens when approver is not in system?
   - What happens when workflow times out?
   - What about documents without all required fields?

4. Non-Functional Requirements:
   - Performance: list view refresh time <3s
   - Availability: within business hours
   - Data retention: archive > [X] years
   - Audit trail: who changed what and when

5. Migration Risks:
   - Data type mismatches
   - Missing computed fields
   - Agent logic not replicable in Power Automate
   - PeopleNames.nsf group lookup dependencies

Output: Updated spec with AC/NFR sections
```

**Hand off**: Updated spec with AC/NFR sections.

---

## Phase 4: Implementation Plan

```
Phase 4 → @implementation-plan create build plan from Phase 2 + Phase 3 output:

1. SharePoint List Provisioning Tasks
   ┌─────────────────────────────────────────────────────────────────────┐
   │ Task │ Description │ Priority │ Dependencies │ Status │ Owner │
   ├──────┼─────────────┼──────────┼──────────────┼────────┼───────┤
   │ 1    │ Create list │ High     │ None         │ ☐      │       │
   │ 2    │ Add columns │ High     │ Task 1       │ ☐      │       │
   │ 3    │ Configure   │ High     │ Task 1       │ ☐      │       │
   │      │ views       │          │              │        │       │
   │ 4    │ Set          │ Medium   │ Task 1       │ ☐      │       │
   │      │ permissions  │          │              │        │       │
   └─────────────────────────────────────────────────────────────────────┘

2. Power App Tasks
   ┌─────────────────────────────────────────────────────────────────────┐
   │ Task │ Screen/Component │ Priority │ Dependencies │ Status │ Owner │
   ├──────┼──────────────────┼──────────┼──────────────┼────────┼───────┤
   │ 5    │ New Form screen  │ High     │ Task 1       │ ☐      │       │
   │ 6    │ Edit Form screen │ High     │ Task 5       │ ☐      │       │
   │ 7    │ View screen      │ High     │ Task 5       │ ☐      │       │
   │ 8    │ Dashboard        │ Medium   │ Task 5       │ ☐      │       │
   └─────────────────────────────────────────────────────────────────────┘

3. Power Automate Flow Tasks
   ┌─────────────────────────────────────────────────────────────────────┐
   │ Task │ Flow Name │ Trigger │ Actions │ Priority │ Status │ Owner │
   ├──────┼───────────┼─────────┼─────────┼──────────┼────────┼───────┤
   │ 9    │ Submit    │ New     │ Notify  │ High     │ ☐      │       │
   │      │           │ item    │         │          │        │       │
   │ 10   │ Approval  │ Status  │ 5-stage │ High     │ ☐      │       │
   │      │           │ change  │         │          │        │       │
   │ 11   │ Reminder  │ Daily   │ Email   │ Medium   │ ☐      │       │
   │ 12   │ Archive   │ Monthly │ Move    │ Low      │ ☐      │       │
   └─────────────────────────────────────────────────────────────────────┘

4. Testing Tasks
   ┌─────────────────────────────────────────────────────────────────────┐
   │ Task │ Description │ Priority │ Status │ Owner │
   ├──────┼─────────────┼──────────┼────────┼───────┤
   │ 13   │ Unit tests  │ High     │ ☐      │       │
   │ 14   │ Integration │ High     │ ☐      │       │
   │ 15   │ UAT         │ High     │ ☐      │       │
   └─────────────────────────────────────────────────────────────────────┘

Output: plan/{form-code}-plan.md
```

**Hand off**: `plan/{form-code}-plan.md`.

---

## Phase 5: SharePoint Provisioning

```
Phase 5 → @provision-sharepoint invoke SharePoint Provisioning workflow:

### Step 5.1: Re-confirm Domino Field List
@domino-migration-agent extract final field list from spec/{form-code}-fields-inventory.md — output field names, types, required flags

### Step 5.2: Gap Analysis vs Existing Schema
@power-platform-expert gap-analyze against existing MainDB_{Dept} schema:

Branch A (existing list matches):
→ Add missing columns only
→ No structural changes

Branch B (list exists but schema diverges):
→ Generate delta script
→ Validate column type compatibility
→ Create migration plan

Branch C (no existing list):
→ Create new list from spec
→ Register data source

### Step 5.3: PnP PowerShell Execution
@automate-sharepoint-pnp run PnP PowerShell:

# Connect to site
Connect-PnPOnline -Url "https://ioi.sharepoint.com/sites/[SITENAME]" -Interactive

# Get existing list (Branch A/B)
$list = Get-PnPList -Identity "MainDB_{Dept}"

# OR create new list (Branch C)
New-PnPList -Title "MainDB_{Dept}_Ext_[FormCode]" -Template GenericList

# Add columns
Add-PnPField -List $list -Type Text -DisplayName "Requestor" -InternalName "Requestor" -Required:$true
Add-PnPField -List $list -Type Choice -DisplayName "Status" -InternalName "Status" -Choices @("Draft","Submitted","Approved","Rejected")
# ... repeat for all columns from spec

# Configure views
$view = Get-PnPView -List $list -Identity "All Items"
$view.ViewFields.Add("Requestor")
$view.ViewFields.Add("Status")
$view.Update()
```

### Step 5.4: Register Data Source
@add-sharepoint register data source:

# Update power.config.json
{
  "dataSources": [
    {
      "name": "MainDB_{Dept}_Ext_[FormCode]",
      "type": "sharepoint",
      "siteUrl": "https://ioi.sharepoint.com/sites/[SITENAME]",
      "listName": "MainDB_{Dept}_Ext_[FormCode]",
      "fields": [ ... ]
    }
  ]
}

# Regenerate services
pac modelbuilder build --solutionName [SolutionName]

Output: Provisioned SharePoint list + registered data source + updated power.config.json + regenerated services
```

**Hand off**: Provisioned SharePoint list + registered data source + updated `power.config.json` + regenerated models/services.

---

## Phase 6: Verification

```
Phase 6 → @quality-playbook audit all produced artifacts:

### Audit Checklist:
- [ ] Phase 1: fields-inventory.md complete and accurate
- [ ] Phase 2: migration-spec.md complete and accurate
- [ ] Phase 3: spec has AC, NFR, risks sections
- [ ] Phase 4: plan has task breakdown with priorities and dependencies
- [ ] Phase 5: list provisioned with correct schema
- [ ] Phase 5: power.config.json updated
- [ ] Phase 5: services regenerated

### Verification Steps:
1. Compare Domino field count vs SharePoint column count
   - Expected: [X] fields → Actually: [Y]
   - Gap: [list missing fields]

2. Verify all Choice fields have correct values
3. Verify Person/Group fields resolved correctly
4. Verify calculated fields replicated

### Issues Found:
- [List any gaps, inconsistencies, or missing items]
- Severity: Critical / Major / Minor / Suggestion

### Approval:
- [ ] Spec approved by business
- [ ] Spec approved by technical lead
- [ ] Plan approved by PM

**Done when**: Audit passes with no critical gaps.
```

**Hand off**: Audit result with sign-off.

---

## Execution Checklist

| Phase | Status | Artifact |
|-------|--------|----------|
| 1 | ☐ | `spec/{form-code}-fields-inventory.md` |
| 2 | ☐ | `spec/{form-code}-migration-spec.md` |
| 3 | ☐ | Updated spec with AC/NFR |
| 4 | ☐ | `plan/{form-code}-plan.md` |
| 5 | ☐ | Provisioned list + config + services |
| 6 | ☐ | Audit sign-off |

---

## Error Recovery

### If Phase 1 fails:
```
@domino-migration-agent retry analyze [FORM_CODE] from source/dxl/[FOLDER]/[FILE].xml — focus on:
- Field definitions (all fields, not just first 20)
- Button labels and visibility
- Agent schedules
```

### If Phase 5 (SharePoint) fails:
```
@automate-sharepoint-pnp diagnose:
- Run Get-PnPList -Identity "MainDB_{Dept}_Ext_[FormCode]" to check existence
- Check permissions
- Verify column names don't exceed 32 characters
- Verify choice fields have <200 values
```

### If Phase 5 (Registration) fails:
```
@add-sharepoint troubleshoot:
- Validate power.config.json syntax
- Check PAC CLI is installed
- Verify connection to tenant
```

---

**End-to-End Migration Complete** when all phases pass.
