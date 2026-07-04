---
applyTo: "**/*.pa.yaml"
description: "[DEPRECATED] Canvas App control naming convention. Use canvas-pa-yaml.instructions.md (Section A) instead."
deprecated: true
supersededBy: canvas-pa-yaml.instructions.md
---

> ⚠️ **DEPRECATED** — This file has been consolidated into `.github/instructions/canvas-pa-yaml.instructions.md` (Section A: Control Naming Convention). See that file for all naming rules.
> Do not create new references to this file. Update existing cross-references to point to `canvas-pa-yaml.instructions.md`.

---

# Canvas App Control Naming Convention

**Scope**: All `.pa.yaml` files across all IOI Canvas Apps (`ioicodeapp/canvas-apps/*/Src/`). Every control inside a `Children:` block MUST follow the standardised naming convention.

**Severity levels:**

- **CRITICAL** — Duplicate or ambiguous control names cause Studio compile errors / reference breakage. Fix before merge.
- **IMPORTANT** — Violates convention, adds cognitive load for future maintainers. Fix in same sprint.
- **SUGGESTION** — Future optimisation. Plan for iteration.

> **Why this matters**: After the [2026-06-18 universal rename](https://github.com/ToluVictor/canvas-apps-tools/reports/rename_map_20260618_163814.csv), **30,480 controls across 17 apps** were renamed to this convention. All new and modified controls MUST follow it.

> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the companion
> Screen Requirement Spec covering layout dimensions, typography, color palette,
> container strategy, control properties, screen templates, responsive patterns,
> validation, people integration, and HtmlViewer rules. Use this file for naming
> rules; use the Screen Spec for screen-level design standards.

---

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
SHE_SHETRAIBRIE_Idx_lbl_ReadinessTitle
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

---

## 1. Control Type Prefix Table

### 1.1 Container & Layout Controls

| Prefix | Power Apps Control Type(s)                                                                                                   | Example                              |
| ------ | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------ |
| `con`  | `GroupContainer`, `Container`, `HorizontalContainer`, `VerticalContainer`, `FlexibleContainer`, `ManualLayout`, `AutoLayout` | `ITSSR_New_con_Step1Row`             |
| `scr`  | `Screen`                                                                                                                     | `scrITDashboard` (root screen names) |

### 1.2 Text & Display Controls

| Prefix | Power Apps Control Type(s)    | Example                   |
| ------ | ----------------------------- | ------------------------- |
| `lbl`  | `Label`, `Text`, `ModernText` | `EAF_Det_lbl_StatusFact`  |
| `htm`  | `HtmlText`, `HtmlViewer`      | `ITSSR_Idx_htm_PageTitle` |

### 1.3 Input Controls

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

### 1.4 Data Display Controls

| Prefix | Power Apps Control Type(s)                                  | Example                  |
| ------ | ----------------------------------------------------------- | ------------------------ |
| `gal`  | `Gallery`, `ModernGallery`                                  | `EAF_List_gal_Directory` |
| `frm`  | `Form`, `EditForm`, `ViewForm`, `NewForm`, `SharePointForm` | `ITSSR_New_frm_Request`  |
| `att`  | `Attachments`                                               | `EAF_New_att_Files`      |

### 1.5 Visual & Media Controls

| Prefix | Power Apps Control Type(s)                      | Example                       |
| ------ | ----------------------------------------------- | ----------------------------- |
| `img`  | `Image`, `ModernImage`                          | `SHE_Idx_img_Logo`            |
| `icn`  | `Icon`, `ModernIcon`                            | `EAF_MgmtRptDash_icn_Refresh` |
| `shp`  | `Shape`, `Rectangle`, `Circle`, `Line`, `Arrow` | `ITSSR_Det_shp_Divider`       |

### 1.6 Component & Special Controls

| Prefix | Power Apps Control Type(s)          | Example                        |
| ------ | ----------------------------------- | ------------------------------ |
| `cmp`  | `CanvasComponent`, `Component`      | `cmpStatusBadge_lbl_BadgeText` |
| `pcf`  | `PCF`, `CustomComponent`            | `EAF_New_pcf_Map`              |
| `tmr`  | `Timer`                             | `Dash_tmr_AutoRefresh`         |
| `pen`  | `PenInput`                          | `EAF_New_pen_Signature`        |
| `rtf`  | `RichTextEditor`                    | `PRF_New_rtf_Description`      |
| `vid`  | `Video`                             | `Training_vid_Tutorial`        |
| `bar`  | `BarcodeScanner`                    | `INV_bar_ScanAsset`            |
| `cal`  | `Calendar`                          | `HR_cal_Leave`                 |
| `cht`  | `Chart`                             | `Dash_cht_Status`              |
| `tab`  | `TabControl`, `Tab`                 | `ITSSR_Idx_tab_Filter`         |
| `mnu`  | `Menu`                              | `App_mnu_Nav`                  |
| `tre`  | `TreeView`                          | `ORG_tre_Structure`            |
| `pro`  | `ProgressBar`                       | `Upload_pro_Indicator`         |
| `map`  | `Map`                               | `SITE_map_Location`            |
| `pdf`  | `PdfViewer`                         | `EAF_Det_pdf_Report`           |
| `rat`  | `Rating`                            | `Feedback_rat_Score`           |
| `piv`  | `Pivot`                             | `Dash_piv_Overview`            |
| `nav`  | `Nav`                               | `SHE_Shell_nav_Menu`           |
| `web`  | `WebResource`                       | `Custom_web_IFrame`            |
| `exp`  | `Export`                            | `Report_exp_CSV`               |
| `ctl`  | _(fallback for unrecognised types)_ | `PRF_Det_ctl_CustomField`      |

---

## 2. Screen Code Derivation

The ScreenCode is automatically derived from the `.pa.yaml` filename. Follow these rules:

### 2.1 Convention

```
ScreenCode = FileName without .pa.yaml suffix, with abbreviations applied
```

### 2.2 Numbered Prefix Stripping

If the filename starts with a number (e.g., `015_IT_EAF_MgmtReportDashboard`), strip the leading number:

```
015_IT_EAF_MgmtReportDashboard → IT_EAF_MgmtReportDashboard
755_SHE_SHETRAIBRIE_Index → SHE_SHETRAIBRIE_Index
```

### 2.3 Abbreviation Rules

Long words are automatically abbreviated to keep ScreenCodes readable:

| Full Word            | Abbreviation |
| -------------------- | ------------ |
| `Management`         | `Mgmt`       |
| `Dashboard`          | `Dash`       |
| `Report`             | `Rpt`        |
| `Submission`         | `Sub`        |
| `Approval(s)`        | `Appr`       |
| `Document`           | `Doc`        |
| `Configuration`      | `Cfg`        |
| `Administration`     | `Admin`      |
| `Information`        | `Info`       |
| `Department`         | `Dept`       |
| `Index`              | `Idx`        |
| `Details` / `Detail` | `Det`        |
| `Screen`             | `Scr`        |

### 2.4 Component Files

For files under `Components/`, the ScreenCode IS the component name (no renaming):

```
Src/Components/cmpStatusBadge.pa.yaml → ScreenCode = cmpStatusBadge
Src/Components/cmpApprovalPanel.pa.yaml → ScreenCode = cmpApprovalPanel
```

Components are shared across screens so they keep their own identifier prefix.

### 2.5 App Root

```
Src/App.pa.yaml → ScreenCode = App
```

---

## 3. Component vs. Screen Rules

### 3.1 Screen Controls (Files in `Forms/` or flat `Src/`)

- **MUST** have the ScreenCode as prefix
- Example: `IT_EAF_MgmtRptDash_con_MgmtRoot`

### 3.2 Component Controls (Files in `Components/`)

- **MUST** have the component name as prefix
- Example: `cmpApprovalActionPanel_lbl_ApprovalTitle`
- Component controls also get a type prefix (`_lbl_`, `_con_`, `_btn_`, etc.)
- This makes them unique even when the same component is instantiated in multiple screens

---

## 4. Numbered Suffix Handling

Controls with numbered suffixes (e.g., `conMgmtBar1`, `conMgmtBar6`, `mclFieldRow1`) **keep the number** but gain the ScreenCode prefix:

```
conMgmtBar1 → IT_EAF_MgmtRptDash_con_MgmtBar1
conMgmtBar6 → IT_EAF_MgmtRptDash_con_MgmtBar6
mclFieldRow1 → LVE_Form_gal_mclFieldRow1
```

**Exception**: If a numbered suffix represents a true template row that could have a meaningful name, prefer replacing the number with a descriptive purpose (e.g., `conMgmtBar1` → `con_HeaderBar`, `conMgmtBar2` → `con_ChartBar`).

---

## 5. Duplicate Prevention

### 5.1 Intra-File Duplicates

If the same purpose name appears twice within one file (e.g., two rows each with a `lbl_RowLabel`), append a sequential counter:

```
cmpFormSection_lbl_RowLabel
cmpFormSection_lbl_RowLabel_2
cmpFormSection_lbl_RowLabel_3
```

### 5.2 Cross-Screen Duplicates

`lblTitle` in two different screens: the ScreenCode prefix makes them unique.

```
IT_EAF_MgmtRptDash_lbl_Title     # Unique
SHE_SHETRAIBRIE_Idx_lbl_Title      # Unique
```

---

## 6. Reserved Keywords — DO NOT RENAME

The following Power Fx reserved identifiers must NEVER appear in a rename operation:

| Keyword      | Reason                                    |
| ------------ | ----------------------------------------- |
| `Parent`     | References the parent container           |
| `Self`       | References the control itself             |
| `ThisItem`   | References current gallery/record context |
| `ThisRecord` | References current record in scope        |
| `App`        | References the application object         |
| `User`       | Function, not a control                   |

These are handled by the Power Fx runtime and cannot be renamed.

---

## 7. Power Fx Reference Updates

When renaming a control, ALL Power Fx references to the old name MUST be updated:

### 7.1 Property Access Patterns

```
OldName.Selected        → NewName.Selected
OldName.Text            → NewName.Text
OldName.Value           → NewName.Value
OldName.Visible         → NewName.Visible
```

### 7.2 Function Call Patterns

```
Reset(OldName)          → Reset(NewName)
SetFocus(OldName)       → SetFocus(NewName)
SubmitForm(OldName)     → SubmitForm(NewName)
```

### 7.3 Collection & Variable Patterns

Controls referenced in collections, galleries, or binding expressions must also be updated. The rename tool (`apply_renames.py`) handles all these patterns automatically using word-boundary-aware regex.

---

## 8. File Structure Reference

### Typical Form Screen (Detail)

```
Screens:
  scrEAFDetail:
    Properties:
      Fill: =RGBA(248,250,253,1)
    Children:
      - IT_EAF_Det_con_ScreenRoot:         # con = GroupContainer
          Control: GroupContainer@1.5.0
          Children:
            - IT_EAF_Det_con_Header:        # con = GroupContainer
                Children:
                  - IT_EAF_Det_lbl_Title:   # lbl = Label
                  - IT_EAF_Det_btn_Back:    # btn = Button
            - IT_EAF_Det_htm_Breadcrumb:    # htm = HtmlViewer
            - IT_EAF_Det_gal_DetailsTable:  # gal = Gallery
            - IT_EAF_Det_con_ActionBar:     # con = GroupContainer
                Children:
                  - IT_EAF_Det_btn_Approve: # btn = Button
                  - IT_EAF_Det_btn_Reject:  # btn = Button
```

### Typical Component

```
ComponentDefinitions:
  cmpStatusBadge:
    Children:
      - cmpStatusBadge_lbl_BadgeText:      # lbl = ModernText
```

---

## 9. Legacy Naming (Before 2026-06-18) — Do Not Use

Before the universal rename, controls used a shorter `<Prefix><Purpose>` convention without the ScreenCode:

| Old (Legacy)        | New (Current)                              |
| ------------------- | ------------------------------------------ |
| `conMgmtHeader`     | `IT_EAF_MgmtRptDash_con_MgmtHeader`        |
| `lblApprovalTitle`  | `cmpApprovalActionPanel_lbl_ApprovalTitle` |
| `cmbMgmtTimePeriod` | `IT_EAF_MgmtRptDash_drp_MgmtTimePeriod`    |
| `btnSubmit`         | `EAF_New_btn_Submit`                       |

**All new and modified files MUST use the new convention only.** The legacy format causes cross-screen name collisions.

---

## 10. Automation Tooling

The following Python scripts in `canvas-apps-tools/` support this convention:

| Script                   | Purpose                                                                                 |
| ------------------------ | --------------------------------------------------------------------------------------- |
| `analyze_controls_v3.py` | Scans all `.pa.yaml` files, inventories controls, detects naming violations             |
| `apply_renames.py`       | Applies rename map CSV to YAML files, updating both definitions and Power Fx references |
| `validate_renames.py`    | Validates that old names are gone and new names are present                             |

### Usage

```bash
# Scan for naming violations
python canvas-apps-tools/analyze_controls_v3.py --full-prefix

# Preview renames (dry run)
python canvas-apps-tools/apply_renames.py reports/rename_map_*.csv --dry-run

# Apply renames for one app
python canvas-apps-tools/apply_renames.py reports/rename_map_*.csv --app=she-forms

# Validate after rename
python canvas-apps-tools/validate_renames.py

# Generate reports (CSV + MD)
python canvas-apps-tools/analyze_controls_v3.py --full-prefix
```

---

## Quick Reference Card

```
┌─────────────────────────────────────────────────────────────┐
│                 Canvas App Naming Convention                │
│                                                             │
│  <ScreenCode>_<TypePrefix>_<Purpose>                        │
│                                                             │
│  ScreenCode ── from filename, no leading number             │
│  TypePrefix ── con lbl btn gal txt drp cmp htm img etc     │
│  Purpose ───── PascalCase, describes control role           │
│                                                             │
│  Example: IT_EAF_MgmtRptDash_con_MgmtHeader                │
│           cmpStatusBadge_lbl_BadgeText                      │
│                                                             │
│  Reserved: Parent, Self, ThisItem, ThisRecord, App, User    │
└─────────────────────────────────────────────────────────────┘
```
