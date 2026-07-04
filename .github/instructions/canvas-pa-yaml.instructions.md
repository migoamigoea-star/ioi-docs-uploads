---
applyTo: "**/*.pa.yaml"
description: "Consolidated Canvas App PA YAML rules — naming convention, HtmlViewer beautification, Power Fx formulas, SharePoint schemas, and compliance standards for IOI .pa.yaml files. Every agent creating or editing Canvas App YAML MUST follow these rules."
---

# Canvas App PA YAML Rules (Consolidated)

> **This file consolidates 3 previous instructions**: `canvas-app-naming-convention`, `canvas-html-beautify`, and `canvas-powerfx-formulas`.
> All three are **deprecated** — use this file instead.
>
> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the companion Screen Requirement Spec (26 sections covering layout dimensions, typography, color palette, container strategy, responsive patterns, and compliance gates).

**Scope**: All `.pa.yaml` files across all IOI Canvas Apps (`ioicodeapp/canvas-apps/*/Src/`).

---

## Table of Contents

- [Section A: Control Naming Convention](#section-a-control-naming-convention)
- [Section B: HtmlViewer Beautification](#section-b-htmlviewer-beautification)
- [Section C: Power Fx Formula Rules](#section-c-power-fx-formula-rules)
- [Section D: SharePoint Schema (MainDB_IT)](#section-d-sharepoint-schema-maindb_it)
- [Section E: Formula Patterns](#section-e-formula-patterns)
- [Section F: Person/Group Column Handling](#section-f-persongroup-column-handling)
- [Section G: Common Errors & Fixes](#section-g-common-errors--fixes)
- [Section H: Agent Checklist](#section-h-agent-checklist)

---

# Section A: Control Naming Convention

## Convention

```
<ScreenCode>_<ControlTypePrefix>_<Purpose>
```

### Elements

| Segment               | Description                                                               | Example                                       |
| --------------------- | ------------------------------------------------------------------------- | --------------------------------------------- |
| **ScreenCode**        | Unique code derived from the filename; identifies the screen or component | `IT_EAF_MgmtRptDash`                          |
| **ControlTypePrefix** | 2–4 letter abbreviation of the control type                               | `con`, `lbl`, `btn`, `gal`, `txt`, `drp`      |
| **Purpose**           | Descriptive purpose in PascalCase describing the control's role           | `Header`, `Title`, `SubmitBtn`, `MetricLabel` |

### Examples

```
IT_EAF_MgmtRptDash_con_MgmtRoot
IT_EAF_MgmtRptDash_lbl_MgmtPageTitle
IT_EAF_MgmtRptDash_drp_MgmtTimePeriod
IT_EAF_MgmtRptDash_gal_MgmtKPIs
cmpApprovalActionPanel_btn_ApprovalAction
cmpStatusBadge_lbl_BadgeText
HR_Dash_con_screenRoot
```

### Full Examples in YAML

```yaml
# CORRECT — follows convention
- IT_EAF_MgmtRptDash_con_MgmtHeader:
    Control: GroupContainer@1.5.0
    Variant: AutoLayout
    Properties:
      Width: =Parent.Width
    Children:
      - IT_EAF_MgmtRptDash_lbl_Title:
          Control: Label@2.5.1
          Properties:
            Text: ="Management Report"

# WRONG — missing screen code prefix, duplicate-prone
- conMgmtHeader:
    Control: GroupContainer@1.5.0
- lblTitle:
    Control: Label
```

## A1. Control Type Prefix Table

### A1.1 Container & Layout Controls

| Prefix | Power Apps Control Type(s)                                                                                                   | Example                              |
| ------ | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| `con`  | `GroupContainer`, `Container`, `HorizontalContainer`, `VerticalContainer`, `FlexibleContainer`, `ManualLayout`, `AutoLayout` | `ITSSR_New_con_Step1Row`             |
| `scr`  | `Screen`                                                                                                                     | `scrITDashboard` (root screen names) |

### A1.2 Text & Display Controls

| Prefix | Power Apps Control Type(s)    | Example                   |
| ------ | ----------------------------- | ------------------------- |
| `lbl`  | `Label`, `Text`, `ModernText` | `EAF_Det_lbl_StatusFact`  |
| `htm`  | `HtmlText`, `HtmlViewer`      | `ITSSR_Idx_htm_PageTitle` |

### A1.3 Input Controls

| Prefix | Power Apps Control Type(s)                             | Example                    |
| ------ | ------------------------------------------------------ | -------------------------- |
| `btn`  | `Button`, `ModernButton`, `IconButton`                 | `PRF_Det_btn_Approve`      |
| `txt`  | `TextInput`, `ModernTextInput`                         | `SRL_New_txt_ServerOther`  |
| `drp`  | `Dropdown`, `ModernDropdown`, `Classic/DropDown`       | `EAF_New_drp_Category`     |
| `cmb`  | `ComboBox`, `ModernComboBox`, `ModernCombobox`         | `PRF_Det_cmb_Status`       |
| `chk`  | `Checkbox`, `ModernCheckbox`                           | `NIR_New_chk_AgreeTerms`   |
| `rdo`  | `Radio`, `ModernRadio`                                 | `SHE_New_rdo_Severity`     |
| `tgl`  | `Toggle`, `ModernToggle`                               | `UR_New_tgl_Active`        |
| `sli`  | `Slider`, `ModernSlider`                               | `PRF_New_sli_Priority`     |
| `dtp`  | `DatePicker`, `ModernDatePicker`, `Classic/DatePicker` | `LVE_New_dtp_FromDate`     |
| `lst`  | `ListBox`, `ModernListBox`                             | `ITSSR_New_lst_Department` |

### A1.4 Data Display Controls

| Prefix | Power Apps Control Type(s)                                  | Example                  |
| ------ | ----------------------------------------------------------- | ------------------------ |
| `gal`  | `Gallery`, `ModernGallery`                                  | `EAF_List_gal_Directory` |
| `frm`  | `Form`, `EditForm`, `ViewForm`, `NewForm`, `SharePointForm` | `ITSSR_New_frm_Request`  |
| `att`  | `Attachments`                                               | `EAF_New_att_Files`      |

### A1.5 Visual & Media Controls

| Prefix | Power Apps Control Type(s)                      | Example                       |
| ------ | ----------------------------------------------- | ----------------------------- |
| `img`  | `Image`, `ModernImage`                          | `SHE_Idx_img_Logo`            |
| `icn`  | `Icon`, `ModernIcon`                            | `EAF_MgmtRptDash_icn_Refresh` |
| `shp`  | `Shape`, `Rectangle`, `Circle`, `Line`, `Arrow` | `ITSSR_Det_shp_Divider`       |

### A1.6 Component & Special Controls

| Prefix | Power Apps Control Type(s)     | Example                        |
| ------ | ------------------------------ | ------------------------------ |
| `cmp`  | `CanvasComponent`, `Component` | `cmpStatusBadge_lbl_BadgeText` |
| `pcf`  | `PCF`, `CustomComponent`       | `EAF_New_pcf_Map`              |
| `tmr`  | `Timer`                        | `Dash_tmr_AutoRefresh`         |
| `pen`  | `PenInput`                     | `EAF_New_pen_Signature`        |
| `rtf`  | `RichTextEditor`               | `PRF_New_rtf_Description`      |
| `vid`  | `Video`                        | `Training_vid_Tutorial`        |
| `bar`  | `BarcodeScanner`               | `INV_bar_ScanAsset`            |
| `cal`  | `Calendar`                     | `HR_cal_Leave`                 |
| `cht`  | `Chart`                        | `Dash_cht_Status`              |
| `tab`  | `TabControl`, `Tab`            | `ITSSR_Idx_tab_Filter`         |
| `mnu`  | `Menu`                         | `App_mnu_Nav`                  |
| `tre`  | `TreeView`                     | `ORG_tre_Structure`            |
| `pro`  | `ProgressBar`                  | `Upload_pro_Indicator`         |
| `map`  | `Map`                          | `SITE_map_Location`            |
| `pdf`  | `PdfViewer`                    | `EAF_Det_pdf_Report`           |
| `rat`  | `Rating`                       | `Feedback_rat_Score`           |

## A2. Screen Code Derivation

```
ScreenCode = FileName without .pa.yaml suffix, with abbreviations applied
```

**Numbered Prefix Stripping**: If the filename starts with a number, strip it:

```
015_IT_EAF_MgmtReportDashboard → IT_EAF_MgmtReportDashboard
```

**Abbreviation Rules**:

| Full Word       | Abbreviation | Full Word            | Abbreviation |
| --------------- | ------------ | -------------------- | ------------ |
| `Management`    | `Mgmt`       | `Dashboard`          | `Dash`       |
| `Report`        | `Rpt`        | `Submission`         | `Sub`        |
| `Approval(s)`   | `Appr`       | `Document`           | `Doc`        |
| `Configuration` | `Cfg`        | `Administration`     | `Admin`      |
| `Information`   | `Info`       | `Department`         | `Dept`       |
| `Index`         | `Idx`        | `Details` / `Detail` | `Det`        |
| `Screen`        | `Scr`        |                      |              |

**Component Files**: ScreenCode = component name (no renaming):

```
Src/Components/cmpStatusBadge.pa.yaml → ScreenCode = cmpStatusBadge
```

**App Root**: `Src/App.pa.yaml` → ScreenCode = `App`

## A3. Component vs. Screen Rules

- **Screen controls** (files in `Forms/` or `Src/`): MUST have the ScreenCode as prefix
- **Component controls** (files in `Components/`): MUST have the component name as prefix

## A4. Duplicate Prevention

If the same purpose appears twice within one file, append a sequential counter:

```yaml
cmpFormSection_lbl_RowLabel
cmpFormSection_lbl_RowLabel_2
cmpFormSection_lbl_RowLabel_3
```

## A5. Reserved Keywords — DO NOT RENAME

`Parent`, `Self`, `ThisItem`, `ThisRecord`, `App`, `User` — these are Power Fx runtime identifiers.

## A6. Legacy Naming — Do Not Use

| Old (Legacy)       | New (Current)                              |
| ------------------ | ------------------------------------------ |
| `conMgmtHeader`    | `IT_EAF_MgmtRptDash_con_MgmtHeader`        |
| `lblApprovalTitle` | `cmpApprovalActionPanel_lbl_ApprovalTitle` |
| `btnSubmit`        | `EAF_New_btn_Submit`                       |

## A7. Power Fx Reference Updates

When renaming a control, ALL Power Fx references to the old name MUST be updated.

### A7.1 Property Access Patterns

```
OldName.Selected        -> NewName.Selected
OldName.Text            -> NewName.Text
OldName.Value           -> NewName.Value
OldName.Visible         -> NewName.Visible
```

### A7.2 Function Call Patterns

```
Reset(OldName)          -> Reset(NewName)
SetFocus(OldName)       -> SetFocus(NewName)
SubmitForm(OldName)     -> SubmitForm(NewName)
```

### A7.3 Collection & Variable Patterns

Controls referenced in collections, galleries, or binding expressions must also be updated.

## A8. Standard File Structure Patterns

### Typical Form Screen (Detail)

```
Screens:
  scrEAFDetail:
    Children:
      - IT_EAF_Det_con_ScreenRoot
          Children:
            - IT_EAF_Det_con_Header
                Children:
                  - IT_EAF_Det_lbl_Title
                  - IT_EAF_Det_btn_Back
            - IT_EAF_Det_htm_Breadcrumb
            - IT_EAF_Det_gal_DetailsTable
            - IT_EAF_Det_con_ActionBar
                Children:
                  - IT_EAF_Det_btn_Approve
                  - IT_EAF_Det_btn_Reject
```

### Typical Component

```
ComponentDefinitions:
  cmpStatusBadge:
    Children:
      - cmpStatusBadge_lbl_BadgeText
```

## A9. Naming Automation Tooling

The following scripts in `canvas-apps-tools/` support convention enforcement:

| Script                   | Purpose                                                  |
| ------------------------ | -------------------------------------------------------- |
| `analyze_controls_v3.py` | Scans all `.pa.yaml` files and detects naming violations |
| `apply_renames.py`       | Applies rename maps and updates Power Fx references      |
| `validate_renames.py`    | Validates old names are removed and new names exist      |

### Usage

```bash
python canvas-apps-tools/analyze_controls_v3.py --full-prefix
python canvas-apps-tools/apply_renames.py reports/rename_map_*.csv --dry-run
python canvas-apps-tools/apply_renames.py reports/rename_map_*.csv --app=she-forms
python canvas-apps-tools/validate_renames.py
```

## A10. Quick Reference Card

```
<ScreenCode>_<TypePrefix>_<Purpose>

ScreenCode  -> from filename (strip numeric prefix)
TypePrefix  -> con lbl btn gal txt drp cmb htm img icn frm ...
Purpose     -> PascalCase, descriptive role

Reserved: Parent, Self, ThisItem, ThisRecord, App, User
```

---

# Section B: HtmlViewer Beautification

## B1. When to Upgrade a Section to HtmlText

| If the section has…               | Upgrade to HtmlText? | Why                                   |
| --------------------------------- | :------------------: | ------------------------------------- |
| Single-colour, single-weight text |    ❌ Keep Label     | Label is lighter                      |
| Mixed bold + normal in one line   |     ✅ HtmlText      | Label cannot do inline formatting     |
| Status with colour-coded text     |     ✅ HtmlText      | `<span style='color:...'>`            |
| Badge / pill with icon            |     ✅ HtmlText      | Flex layout + SVG inline              |
| Alert / warning bar               |     ✅ HtmlText      | Background + border + icon            |
| KPI number card                   |     ✅ HtmlText      | Large number + label + optional delta |
| Data row with field label + value |     ✅ HtmlText      | Two-column flex layout                |
| Branded header strip              |     ✅ HtmlText      | Logo badge + department name          |
| Simple heading or divider         |    ❌ Keep Label     | Overhead not justified                |

## B2. IOI Brand Tokens

| Token     | Hex       | Use                            |
| --------- | --------- | ------------------------------ |
| Navy      | `#003366` | Headers, badges, primary text  |
| White     | `#FFFFFF` | Text on navy, card backgrounds |
| Body Text | `#1F2937` | Primary paragraph text         |
| Muted     | `#6B7280` | Labels, metadata, secondary    |
| Subtle    | `#9CA3AF` | Disabled, hints                |
| Border    | `#E5E7EB` | Dividers, card borders         |
| Surface   | `#F9FAFB` | Alternate row bg, cards        |
| Green     | `#16A34A` | Approved, success, verified    |
| Amber     | `#F59E0B` | Pending, caution               |
| Red       | `#DC2626` | Rejected, critical             |

**Font**: Always use `font-family:'Segoe UI'` or `font-family:Lato`.

## B3. Beautification Patterns

### Screen Header — Branded Strip

```yaml
HeaderStrip:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;align-items:center;gap:10px;font-family:Lato;'><div style='width:32px;height:32px;border-radius:8px;background:#003366;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;'>IOI</div><div><div style='font-size:15px;font-weight:700;color:#003366;'>" & ThisItem.FormTitle & "</div><div style='font-size:11px;color:#6B7280;'>Form Code: " & ThisItem.FormCode & "</div></div></div>"
    AutoHeight: =true
```

### Status / Workflow Badge

```yaml
StatusBadge:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:inline-flex;align-items:center;gap:6px;padding:4px 12px;border-radius:999px;font-family:Lato;font-size:12px;font-weight:600;background:" & Switch(ThisItem.Status.Value, "Approved", "#DCFCE7", "Pending", "#FEF3C7", "Rejected", "#FEE2E2", "#F3F4F6") & ";color:" & Switch(ThisItem.Status.Value, "Approved", "#166534", "Pending", "#92400E", "Rejected", "#991B1B", "#374151") & ";'>" & Switch(ThisItem.Status.Value, "Approved", "✓ Approved", "Pending", "◷ Pending", "Rejected", "✗ Rejected", ThisItem.Status.Value) & "</div>"
    AutoHeight: =true
```

### Alert / Banner Bar

```yaml
AlertBanner:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='padding:12px 16px;border-radius:8px;background:linear-gradient(90deg,#7F1D1D,#DC2626);color:#fff;font-family:Lato;font-size:13px;font-weight:600;display:flex;align-items:center;gap:10px;'><span style='font-size:18px;'>⚠</span> MANUAL OVERRIDE ACTIVE</div>"
    AutoHeight: =true
```

### KPI / Metric Card

```yaml
KpiPending:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='padding:14px;border-radius:10px;background:#fff;border:1px solid #E5E7EB;font-family:Lato;'><div style='font-size:11px;color:#9CA3AF;font-weight:500;text-transform:uppercase;letter-spacing:0.5px;'>PENDING</div><div style='font-size:26px;font-weight:700;color:#003366;margin-top:4px;'>" & CountIf(MainDB_IT, Status.Value="Pending") & "</div></div>"
    AutoHeight: =true
```

### Field Display Row (label + value)

```yaml
FieldRow:
  Control: HtmlText@0.0.45
  Properties:
    HtmlText: ="<div style='display:flex;justify-content:space-between;align-items:center;font-family:Lato;font-size:13px;padding:6px 0;border-bottom:1px solid #F3F4F6;'><span style='color:#6B7280;'>Requested By</span><span style='color:#111827;font-weight:600;'>" & ThisItem.RequestedBy & "</span></div>"
    AutoHeight: =true
```

## B4. HtmlViewer Rules

1. **Display-only** — HtmlText has no `OnSelect`. Never put clickable `<a>` tags in it.
2. **Single quotes in HTML** — HTML attribute values must use `'`. Power Fx strings use `"`.
3. **SVG colours are strings** — Use `#16A34A` inside SVG `fill`/`stroke`, never `RGBA()`.
4. **Always `AutoHeight: =true`** — Let content determine height. Manual height clips.
5. **Wrap in root `<div>`** — Every HtmlText string starts with `<div style='...'>` containing `font-family`.
6. **Don't overuse** — Simple single-style text stays as `Label`. HtmlText adds rendering cost.
7. **Dynamic values with `&`** — Concatenate data: `"...text..." & ThisItem.Field & "...more..."`.
8. **`|-` for multi-line** — Use YAML block scalar for long HTML blocks.

---

# Section C: Power Fx Formula Rules

## C1: All Formulas Start with `=`

- **Severity**: CRITICAL
- Every Power Fx expression in a `.pa.yaml` property MUST begin with `=`.

```yaml
# CORRECT
Text: =ThisItem.Title
Visible: =varShowPanel

# WRONG — missing = prefix
Text: ThisItem.Title
```

## C2: Use Multiline Block Scalar for Complex Formulas

- **Severity**: CRITICAL
- When a formula contains `#` (YAML comment) or `:` (YAML mapping), use `|-` block scalar.

```yaml
# SIMPLE — single line is OK
Visible: =varShowPanel

# COMPLEX — multiline required (contains : and multiple lines)
OnSelect: |-
  =Set(gblITTheme, { PrimaryColor: RGBA(0,32,70,1) });
  ClearCollect(colKPIs, { Label: "Total", Value: Text(CountRows(Filter(MainDB_IT, FormCode = "ITSSR"))) })
```

## C3: No C-Style Escaping in Formulas

- **Severity**: CRITICAL
- `\n` is NOT a newline in Power Fx — it's a literal backslash-n.
- Use YAML multiline block scalars (`|`, `|-`, `|+`) for multi-line content.

## C4: Chaining Multiple Actions with `;`

- **Severity**: IMPORTANT
- In behavior formulas (`OnSelect`, `OnVisible`), chain actions with `;`.

```yaml
OnSelect: |-
  =Set(varLoading, true);
  Patch(MainDB_IT, ThisItem, { CurrentStatus: { Value: "Approved" } });
  Set(varLoading, false);
  Navigate(scrSuccess, ScreenTransition.Fade)
```

## C5: Prefer Declarative Over Imperative

- **Severity**: IMPORTANT
- Use formula-driven properties (auto-recalculate) instead of imperative `Set()` + `UpdateContext()`.

```yaml
# GOOD — declarative, auto-updates
Items: =Filter(MainDB_IT, FormCode = "ITSSR" && CurrentStatus.Value = "Active")
```

## C6: Naming Conventions

### C6.1 Variable Naming

| Pattern | Scope             | Example                                                                         |
| ------- | ----------------- | ------------------------------------------------------------------------------- |
| `gbl*`  | Global (Set)      | `gblITTheme`, `gblReplicaFormCode`, `gblReplicaSelectedRecord`, `gblIsReadOnly` |
| `var*`  | Context or Global | `varLoading`, `varDeptFilter`, `varSubmitting`                                  |
| `col*`  | Collection        | `colMgmtKPIs`, `colRecentTickets`                                               |

### C6.2 Screen Naming

- Screen names: `scr{FormCode}{ScreenType}` — e.g., `scrITSSRMgmtReport`, `scrSHEForms`
- No spaces, PascalCase after prefix

## C7: Theme Object Structure

Every screen MUST set `gblITTheme` in `OnVisible`:

```yaml
OnVisible: |-
  =Set(gblITTheme, {
    PrimaryColor: RGBA(0,32,70,1),
    SecondaryColor: RGBA(80,95,118,1),
    AccentColor: RGBA(37,99,235,1),
    LightBg: RGBA(248,250,253,1),
    Surface: RGBA(255,255,255,1),
    SuccessColor: RGBA(22,163,74,1),
    WarningColor: RGBA(245,158,11,1),
    DangerColor: RGBA(220,38,38,1),
    TextPrimary: RGBA(26,27,30,1),
    TextSecondary: RGBA(68,71,78,1),
    BorderColor: RGBA(196,198,207,1),
    SoftBlue: RGBA(214,227,255,1),
    PrimaryContainer: RGBA(27,54,93,1),
    SurfaceContainerLow: RGBA(244,243,247,1),
    SurfaceContainerHigh: RGBA(233,231,235,1)
  })
```

## C8: Connector Rules

### C8.1 Use `Office365Users` for Real Person Identity

If a field represents a person (name, email, requestor, approver, manager, HOD), prefer `Office365Users` over plain text:

```powerfx
// Current user
User().FullName
User().Email

// Profile enrichment
Office365Users.MyProfile().DisplayName
Office365Users.MyProfile().Department

// Specific person
Office365Users.UserProfileV2(txtEmail.Text).displayName

// Manager lookup
Office365Users.ManagerV2(txtEmail.Text).displayName

// Search people for picker
Office365Users.SearchUserV2({ searchTerm: txtSearch.Text, top: 10 }).value
```

### C8.2 Connector Responsibility Split

| Use Case                | Preferred Connector / Pattern              |
| ----------------------- | ------------------------------------------ |
| Show current user       | `User()` or `Office365Users.MyProfile()`   |
| Show another person     | `Office365Users.UserProfileV2()`           |
| Search people           | `Office365Users.SearchUserV2()`            |
| Show manager            | `Office365Users.ManagerV2()`               |
| Send email              | `Office365Outlook.SendEmailV2()`           |
| Calendar / room booking | Power Automate flow using Outlook calendar |
| Approval workflow       | Power Automate flow from Canvas app        |

### C8.3 Approvals Should Run Through Power Automate

```powerfx
Set(varApprovalResult, Flow_SendApproval.Run(
  Text(ThisItem.ID), ThisItem.Title, ThisItem.CurrentApprover_Email, txtComments.Text
))
```

---

# Section D: SharePoint Schema (MainDB_IT)

## D1. Architecture

IOI uses a **single wide-column table** per department with `FormCode` discriminator. All forms write to the same `MainDB_IT` list.

**IT Portal Site**: `https://ioioi.sharepoint.com/sites/ioi-portal-it`

### Core System Columns (All Forms)

| Internal Name           | Type           | Required | Notes                                     |
| ----------------------- | -------------- | :------: | ----------------------------------------- |
| `Title`                 | Single line    |   Yes    | Primary identifier                        |
| `ID`                    | Number         |   Auto   | SharePoint auto-generated                 |
| `FormCode`              | Single line    |   Yes    | Discriminator: `ITSSR`, `EAF`, `HI`, etc. |
| `CurrentStatus`         | Choice         |   Yes    | **Must access as `CurrentStatus.Value`**  |
| `WorkflowStage`         | Number         |    —     | Numeric workflow step                     |
| `SubmittedBy`           | Person/Group   |    —     | SharePoint Person column                  |
| `SubmittedDate`         | DateTime       |    —     | Submission timestamp                      |
| `SubmittedBy_Email`     | Single line    |    —     | Submitter email (text)                    |
| `SubmittedBy_Name`      | Single line    |    —     | Submitter display name                    |
| `Requestor_Name`        | Person/Group   |    —     | Requestor                                 |
| `Requestor_Email`       | Single line    |    —     | Requestor email (text)                    |
| `CurrentApprover_Email` | Single line    |    —     | Active approver email                     |
| `ApprovedBy_Email`      | Single line    |    —     | Final approver email                      |
| `ApprovedBy_Name`       | Single line    |    —     | Final approver name                       |
| `Subject`               | Single line    |    —     | Ticket/request subject                    |
| `Company`               | Choice         |    —     | Company entity                            |
| `Department`            | Single line    |    —     | Department name                           |
| `Site`                  | Choice         |    —     | `Johor`, `Penang`, `Prai`, `KL`, `Both`   |
| `IsLocked`              | Yes/No         |    —     | Record lock flag                          |
| `Remarks`               | Multiple lines |    —     | General remarks                           |
| `Comments`              | Multiple lines |    —     | Comments history                          |
| `WorkflowAuditJson`     | Multiple lines |    —     | JSON audit trail                          |

## D2. CurrentStatus Choice Values

```
Active, Approved, Closed, Draft, Sent, Verified, Withdrawn,
Pending ABAPER, Pending Acceptance, Pending Approval A, Pending Approval B,
Pending Authority 1, Pending Authority 2, Pending BASIS,
Pending Department Head, Pending Director, Pending ED Approval,
Pending IT Approval, Pending IT Manager, Pending ISG, Pending Review,
In Progress, Submitted, Accepted, Completed, Denied,
Open, Rescheduled, Overdue, On Hold, Cancelled
```

> **Always use `Coalesce()` for safe access**: `Coalesce(ThisRecord.CurrentStatus.Value, ThisRecord.Status.Value, "Submitted")`

## D3. Multi-Department Portals

| Dept  | Department             | Main List    | Site URL         |
| ----- | ---------------------- | ------------ | ---------------- |
| `IT`  | Information Technology | `MainDB_IT`  | `ioi-portal-it`  |
| `HR`  | Human Resources        | `MainDB_HR`  | `ioi-portal-hr`  |
| `FIN` | Finance                | `MainDB_FIN` | `ioi-portal-fin` |
| `ENG` | Engineering            | `MainDB_ENG` | `ioi-portal-eng` |
| `PRD` | Production             | `MainDB_PRD` | `ioi-portal-prd` |
| `STR` | Stores                 | `MainDB_STR` | `ioi-portal-str` |
| `SHE` | SHE                    | `MainDB_SHE` | `ioi-portal-she` |
| `QA`  | Quality Assurance      | `MainDB_QA`  | `ioi-portal-qa`  |
| `PUR` | Purchasing             | `MainDB_PUR` | `ioi-portal-pur` |
| `MKT` | Marketing              | `MainDB_MKT` | `ioi-portal-mkt` |
| `LOG` | Logistics              | `MainDB_LOG` | `ioi-portal-log` |
| `MTN` | Maintenance            | `MainDB_MTN` | `ioi-portal-mtn` |

## D4. MainDB_IT Extension Lists (Authoritative)

| List                    | Purpose                                   |
| ----------------------- | ----------------------------------------- |
| `MainDB_IT_Ext_Support` | ITSSR details and activity logs           |
| `MainDB_IT_Ext_Assets`  | Hardware inventory and server checklist   |
| `MainDB_IT_Ext_SAP`     | SAP change request and sign-off data      |
| `MainDB_IT_Ext_Access`  | EAF/NIR/RS/SFAR/UR/PRF approval data      |
| `MainDB_IT_Ext_Infra`   | Server room access, events, restoration   |
| `MainDB_IT_Ext_Docs`    | Policy and information broadcast metadata |
| `MainDB_IT_Attachments` | Attachment document library               |

## D5. Form-Specific Prefix Columns

MainDB*IT stores form-specific fields with the form code prefix (for example: `ITSSR*_`, `EAF\__`, `HI*\*`, `NIR*_`, `PRF\__`, `RS*\*`, `SFAR*_`, `UR\__`).

Rules:

1. Use exact internal column names.
2. Do not remove form prefixes in formulas.
3. Keep Patch payload keys aligned with real SharePoint internal names.
4. Use `.Value` for Choice columns and expanded object patterns for Person columns.

## D6. Config and Reference Lists

Use reference/config lists for lookup-driven values. Typical list families include:

- `config_*` (settings, approver matrix, companies, departments)
- `ref_*` (department/company lookups)
- `userroles` / `user_profiles` / role assignment lists
- `routing*` / `approver*` / `workflowaudit*` / `notificationlog*`

Do not hardcode lookup values when a maintained reference list exists.

## D7. Schema Safety Rules

1. Include `FormCode` filter in every MainDB_IT query.
2. Use safe access (`Coalesce`) for nullable fields.
3. Confirm whether a field lives in MainDB_IT or an extension list before writing formulas.
4. For parent-child patterns, link by `ParentID` and preserve `ParentFormCode`.
5. For person identity and profile behavior, combine SharePoint Person columns with `Office365Users` where needed.

## D8. High-Risk Schema Validation

Before merging `.pa.yaml` changes, verify:

- Main list and extension list boundaries are respected.
- New field references exist in SharePoint with exact internal names.
- `Patch` payload fields match SharePoint type expectations.
- Any new lookup or choice source uses a maintained reference list.

## D9. Parent-Child Pattern Reference

Where extension lists are used, enforce this pattern:

```powerfx
// Parent record
Set(gblParentID, ThisItem.ID);

// Child records
Filter(MainDB_IT_Ext_Support, ParentID.Id = gblParentID)
```

## D10. Cross-Site Awareness

For multi-site deployments (Johor, Penang, Prai, KL), ensure formula logic does not hardcode one site unless explicitly required. Site-aware filters should use configured values from record/site metadata.

---

# Section E: Formula Patterns

## E1: Filtering by FormCode

- **Severity**: CRITICAL
- EVERY query to MainDB_IT MUST include `FormCode = "{code}"` as the FIRST filter condition.

```yaml
# CORRECT
Items: =Filter(MainDB_IT, FormCode = "ITSSR")

# WRONG — returns all forms
Items: =MainDB_IT
```

## E2: Accessing Choice Columns

- **Severity**: CRITICAL
- Choice columns MUST be accessed with `.Value`.

```yaml
# CORRECT
Text: =ThisItem.CurrentStatus.Value

# WRONG — returns object, not text
Text: =ThisItem.CurrentStatus
```

## E3: Safe Column Access with Coalesce

```yaml
# CORRECT — safe fallback chain
Text: =Coalesce(ThisRecord.Subject, ThisRecord.Title, Text("ITSSR-" & ThisRecord.ID))

# CORRECT — safe status with fallback
Text: =Coalesce(ThisRecord.CurrentStatus.Value, ThisRecord.Status.Value, "Submitted")
```

## E4: Patch — Update Existing Record

```yaml
OnSelect: |-
  =Patch(MainDB_IT, ThisItem, {
    CurrentStatus: { Value: "Approved" },
    ApprovedBy_Email: Lower(User().Email),
    ApprovedBy_Name: User().FullName,
    Remarks: txtRemarks.Text
  });
  Notify("Record approved.", NotificationType.Success);
  Back()
```

## E5: Patch — Create New Record

```yaml
OnSelect: |-
  =Patch(MainDB_IT, Defaults(MainDB_IT), {
    Title: txtSubject.Text,
    FormCode: "ITSSR",
    CurrentStatus: { Value: "Submitted" },
    SubmittedBy_Email: Lower(User().Email),
    SubmittedBy_Name: User().FullName,
    SubmittedDate: Now(),
    Subject: txtSubject.Text,
    Requestor_Email: Lower(User().Email),
    Requestor_Name: { '@odata.type': "#Microsoft.Azure.Connectors.SharePoint.SPListExpandedUser", Claims: "i:0#.f|membership|" & Lower(User().Email), DisplayName: User().FullName, Email: Lower(User().Email) }
  });
  Notify("Ticket created.", NotificationType.Success)
```

## E6: LookUp — Find Single Record

```yaml
# CORRECT
Default: =LookUp(MainDB_IT, ID = gblSelectedID).Subject
Text: =LookUp(MainDB_IT, ID = gblSelectedID).CurrentStatus.Value
```

## E7: CountRows with Filter

```yaml
# CORRECT (CountIf has delegation issues — prefer CountRows + Filter)
Text: =Text(CountRows(Filter(MainDB_IT, FormCode = "ITSSR")))
```

## E8: ForAll — Transform Records

```yaml
ClearCollect(colRecentTickets,
  ForAll(
    FirstN(SortByColumns(Filter(MainDB_IT, FormCode = "ITSSR"), "Modified", SortOrder.Descending), 10),
    {
      ID: ThisRecord.ID,
      Title: Coalesce(ThisRecord.Subject, ThisRecord.Title, Text("ITSSR-" & ThisRecord.ID)),
      Status: Coalesce(ThisRecord.CurrentStatus.Value, ThisRecord.Status.Value, "Submitted"),
      Department: Coalesce(ThisRecord.Department, "Unknown"),
      SubmittedDate: Coalesce(ThisRecord.SubmittedDate, ThisRecord.Created)
    }
  )
)
```

## E9: SortByColumns — Sort Results

```yaml
Items: =SortByColumns(Filter(MainDB_IT, FormCode = "ITSSR"), "Modified", SortOrder.Descending)
```

## E10: Search — Text Search

```yaml
Items: =Search(Filter(MainDB_IT, FormCode = "ITSSR"), txtSearch.Text, "Title", "Subject")
```

## E11: RemoveIf — Delete Records

- **Severity**: CRITICAL — always include FormCode guard

```yaml
OnSelect: |-
  =RemoveIf(MainDB_IT, ID = ThisItem.ID && FormCode = "ITSSR");
  Notify("Record deleted.", NotificationType.Information)
```

## E12: Collection Patterns

```yaml
# Initialize
ClearCollect(colMgmtKPIs,
  { KPILabel: "Total", KPIValue: Text(CountRows(Filter(MainDB_IT, FormCode = "ITSSR"))) },
  { KPILabel: "Pending", KPIValue: "12" }
)

# Append
Collect(colAuditLog, { Action: "Approved", Actor: User().FullName, Timestamp: Now() })

# Clear
Clear(colTempData)
```

## E13: Status Badge Colors

```yaml
Fill: =Switch(ThisItem.CurrentStatus.Value,
  "Submitted", RGBA(245,158,11,0.12),
  "Approved", RGBA(22,163,74,0.12),
  "Rejected", RGBA(220,38,38,0.12),
  RGBA(233,231,235,1))

Color: =Switch(ThisItem.CurrentStatus.Value,
  "Submitted", gblITTheme.WarningColor,
  "Approved", gblITTheme.SuccessColor,
  "Rejected", gblITTheme.DangerColor,
  gblITTheme.TextSecondary)
```

---

# Section F: Person/Group Column Handling

## F1: Reading Person Columns

```yaml
# Person column display
Text: =ThisItem.Requestor_Name.DisplayName
Text: =Coalesce(ThisItem.Requestor_Name.DisplayName, ThisItem.Requestor_Email, "Unknown")
```

## F2: Writing Person Columns (Patch)

```yaml
Requestor_Name: {
  '@odata.type': "#Microsoft.Azure.Connectors.SharePoint.SPListExpandedUser",
  Claims: "i:0#.f|membership|" & Lower(User().Email),
  DisplayName: User().FullName,
  Email: Lower(User().Email)
}
```

## F3: Recommended Screen-Level People Patterns

```powerfx
// Default current user
Default: =User().FullName
Default: =Lower(User().Email)

// Profile card
Text: =Office365Users.MyProfile().DisplayName
Text: =Coalesce(Office365Users.MyProfile().JobTitle, "Employee")

// Manager display
Text: =Office365Users.ManagerV2(User().Email).displayName

// Search for people picker
Items: =Office365Users.SearchUserV2({ searchTerm: txtSearch.Text, top: 8 }).value
```

---

# Section G: Common Errors & Fixes

| Error                                                   | Cause                          | Fix                                           |
| ------------------------------------------------------- | ------------------------------ | --------------------------------------------- |
| `Invalid name: 'Status'`                                | Choice column without `.Value` | Use `CurrentStatus.Value`                     |
| `Name isn't valid. 'Status' isn't recognized`           | Column doesn't exist           | Check form-specific prefix columns            |
| `The first argument of 'Patch' should be a data source` | `Defaults()` typo              | Use `Defaults(MainDB_IT)`                     |
| `The specified column 'Subject' does not exist`         | Column name typo               | Verify against schema                         |
| `Expected date value`                                   | Passing text to Date column    | Use `Now()`, `DateValue()`, `DateTimeValue()` |
| `Incompatible type`                                     | Wrong type for Choice          | Wrap in `{ Value: "text" }`                   |
| `Delegation warning`                                    | Non-delegable column filter    | Accept 500-row limit or restructure           |

---

# Section H: Agent Checklist

Before writing any `.pa.yaml` formula, verify:

- [ ] Column names match SharePoint schema exactly (case-sensitive)
- [ ] `FormCode` filter included on every MainDB_IT query
- [ ] Choice columns accessed with `.Value`
- [ ] Person columns accessed with `.DisplayName`, `.Email`, `.Claims`
- [ ] `Coalesce()` used for nullable columns
- [ ] `gblITTheme` set in OnVisible of every screen
- [ ] Control names follow prefix convention (`con`/`lbl`/`btn`/`gal`/`cmb`/`txt`/`icn`/`frm`)
- [ ] `|-` multiline block scalar used for formulas with `#` or `:`
- [ ] All formulas start with `=`
- [ ] No `\n` or escape sequences — use YAML multiline
- [ ] Collection names start with `col`
- [ ] Global variables start with `gbl` or `var`
- [ ] Patch to Choice columns uses `{ Value: "text" }` syntax
- [ ] Person column writes use full `SPListExpandedUser` object
- [ ] HtmlText uses `AutoHeight: =true` and wraps in root `<div>`
- [ ] HtmlText never uses clickable `<a>` tags
- [ ] Status badge uses consistent color mapping from §E13
- [ ] Screen follows standard IOI container hierarchy
- [ ] Screen is PA YAML compliant now, not deferred to cleanup
