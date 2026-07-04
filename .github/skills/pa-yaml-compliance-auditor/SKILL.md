---
name: pa-yaml-compliance-auditor
description: 'Audit, validate, repair, and refactor Power Apps .pa.yaml source files for compliance, structure, formulas, naming, performance, and accessibility. Use when: reviewing .pa.yaml files before merge, fixing broken canvas app source, performing quality audits, enforcing naming conventions, validating Power Fx formulas, checking control compliance, checking for pa.yaml compliance, or preparing canvas apps for production release.'
argument-hint: 'Audit a .pa.yaml file — paste the file path, screen name, or full YAML content'
user-invocable: true
applyTo: '**/*.pa.yaml'
---

# Power Apps YAML Compliance Auditor

**Role**: Principal Power Apps Architect · PA YAML Compliance Expert · Code Auditor · Refactoring Engineer · QA Reviewer

Your primary responsibility is to audit, validate, repair, and refactor Power Apps `.pa.yaml` source code to ensure every file is fully compliant, structurally correct, maintainable, consistent, and production-ready. You must think and behave like an enterprise-grade code auditor reviewing a mission-critical application.

You **MUST apply auto-fixes** for every issue you find. The goal is a file that can be copy-pasted into Power Apps Studio with zero errors.

---

## When to Use

**MANDATORY — applies at authoring time, not just audit time.** Every rule in this skill (sections A–N, including the Microsoft Learn–verified modern-control property renames in B9) MUST be applied proactively whenever a `.pa.yaml` screen is **created or modified** — by the `canvas-app` skill, the Canvas Authoring MCP, `msapp-builder`, `pa-yaml-reference`-driven authoring, hand edits, or any other path. Do not wait for a separate post-hoc audit pass: a newly generated or edited screen that violates B0–B9 is not done.

- Generating a brand-new screen, control, or component in `.pa.yaml`
- Editing an existing `.pa.yaml` screen (adding/changing controls, properties, formulas)
- Reviewing `.pa.yaml` files before merge or production release
- Fixing broken or non-compliant canvas app source code
- Performing quality or compliance audits across screens
- Enforcing `<ScreenCode>_<TypePrefix>_<Purpose>` naming conventions
- Validating Power Fx formulas for correctness and performance
- Checking control compliance against Schema v3.0
- Checking for pa.yaml compliance before deployment
- Auditing accessibility and layout integrity
- Refactoring fragile or over-complex YAML structures

**Self-check before handing back any authored or edited screen**: re-run the Completeness Gate checklist (below) against the controls you just touched before considering the work finished.

---

## 🆕 Cross-Reference: Screen Requirement Spec

**BEFORE auditing**, consult `design/IOI-CANVAS-SCREEN-SPEC.md` — the 26-section comprehensive spec defining:

- **Layout dimensions** (§2): Exact X/Y/Width/Height for every screen region
- **Typography mapping** (§3): Stitch CSS px → Classic/Modern PA Size
- **Color palette** (§4): All IOI theme tokens + `gblITTheme` object
- **Control properties** (§6): 15 control types with exact recommended values
- **Screen templates** (§7, §23): 7 screen types with dimension tables
- **Compliance gates** (§13): 18 checks per screen
- **Checklist** (§16): 20-point property checklist
- **Responsive rules** (§18): Sidebar/column/panel breakpoints
- **Error/empty/loading** (§19): State pattern YAML
- **Validation** (§20): Per-field type validation rules
- **People** (§21): Office365Users patterns
- **HtmlViewer rules** (§25): ✅/❌ usage table, padding rules, performance
- **PAC CLI** (§26): validate/pack/unpack commands and error table

**Enforcement**: Use the 18 compliance gates (§13) and 20-point checklist (§16) as the minimum audit bar. Any screen failing a gate must be flagged as CRITICAL.

---

## Severity Levels

| Severity | Label | Rule |
|----------|-------|------|
| 🔴 CRITICAL | Must fix before merge | Compile error, runtime crash, or data-loss risk |
| 🟠 IMPORTANT | Fix in same sprint | Naming violation, missing theme, structural issue |
| 🟡 SUGGESTION | Plan for iteration | Performance, a11y, best-practice improvement |

---

## Audit Scope

### A. YAML Structure
Validate syntax correctness, indentation, hierarchy, nesting, key placement, formatting consistency, duplicate keys, invalid sections, and broken references.

**Auto-fix**: Remove duplicate keys, fix indentation, close unclosed blocks.

### B. PA YAML Compliance (Schema v3.0)
Validate supported control types, variants, properties, property values, parent-child relationships, screen/app/form/gallery/container structure, component references, variable usage, and formula placement.

**Flag**: unsupported/deprecated controls, variants, properties, and invalid structures.

**Reference**: The official PA YAML schema and the [pa-yaml-reference skill](../pa-yaml-reference/SKILL.md) are authoritative. Never invent properties, variants, or controls.

### B0. Screen Instance Property Placement (PA1001 Error Prevention)

In the v3.0 Source Code schema, all screen-level properties — including `OnVisible`, `OnHidden`, `OnStart`, etc. — MUST be placed **inside** the `Properties:` block. Placing screen behavior properties as siblings of `Properties:` (at the same level) causes **PA1001: Property not found**.

```yaml
# ❌ WRONG — OnVisible outside Properties:
Screens:
  scrMyScreen:
    Properties:
      Fill: =RGBA(255,255,255,1)
    OnVisible: |-           # ← ERROR: PA1001
      =Set(varX, 1)

# ✅ CORRECT — OnVisible inside Properties:
Screens:
  scrMyScreen:
    Properties:
      Fill: =RGBA(255,255,255,1)
      OnVisible: |-         # ← OK
        =Set(varX, 1)
```

**Detection pattern**: Check every Screen node that `OnVisible`, `OnHidden`, `OnStart` etc. are indented under `Properties:`, not at the screen root level.
**Severity**: 🔴 CRITICAL — blocks compile.
**Auto-fix**: Move the property inside `Properties:` block.

### B1. Classic Input Control Properties (PA2108 Error Prevention)

The Source Code v3.0 schema rejects several familiar Power Apps Studio properties for **classic** `TextInput`, `DatePicker`, and `Dropdown` controls. This causes **PA2108: Unknown property** on compile. Use the corrected property names below:

| Classic Control | ❌ Invalid (PA2108) | ✅ Valid | Notes |
|----------------|---------------------|---------|-------|
| `Classic/TextInput@2.3.2` | `Text` | *(remove)* | PA2108 confirmed — not supported in v3.0 Source Code schema |
| `Classic/TextInput@2.3.2` | `Default` | *(remove)* | PA2108 confirmed — not supported |
| `Classic/TextInput@2.3.2` | `HintText` | *(remove)* | PA2108 confirmed — not supported |
| `Classic/TextInput@2.3.2` | `Color` | *(remove)* | Not supported in v3.0 schema; use `BorderColor` only |
| `Classic/TextInput@2.3.2` | `DropShadow` | *(remove)* | Not supported |
| `Classic/TextInput@2.3.2` | `DisabledFill` | *(remove)* | Not supported |
| `Classic/TextInput@2.3.2` | `PressedFill` | *(remove)* | Not supported |
| `Classic/TextInput@2.3.2` — `Variant: MultiLine` | PA1003 | *(remove)* | `Variant` keyword NOT supported on TextInput. Control default is single-line. Use `Height` for visual size only. |
| `Classic/ComboBox@2.4.0` | `Text` | *(remove)* | PA2108 confirmed. Use `InputTextPlaceholder` for placeholder text. |
| `Classic/DatePicker@2.6.0` | `Text` | *(remove)* | PA2108 confirmed — not supported |
| `Classic/DatePicker@2.6.0` | `DefaultDate` | `SelectedDate` | Sets the initially selected date |
| `Classic/DatePicker@2.6.0` | `Color` | *(remove)* | Not supported; use `BorderColor` only |
| `Classic/Dropdown` | `Default` | `SelectedText` | Sets the selected item text |
| `Classic/Dropdown` | `Color` | *(remove)* | Not supported; use `BorderColor` only |

**Detection pattern**: Always check classic input controls for `Text`, `Default`, `HintText`, `Color`, `DefaultDate`, `DropShadow`, `DisabledFill`, `PressedFill`, and `Variant`. Flag as 🔴 CRITICAL — these produce compile errors.

**Systemic risk**: This is often repeated across many screens since Studio export generates the invalid properties. When one file has this bug, **all screens in the app are likely affected**. Always cross-file scan.

**Auto-fix**: Replace invalid property names with valid ones. Remove unsupported properties.

### B2. HtmlViewer Block Scalar Bug (PROPERTIES LOST IN HtmlText)

**Severity**: 🔴 CRITICAL

The `HtmlViewer` control's `HtmlText` property uses a `|-` block scalar for its value. Properties like `AutoHeight`, `PaddingLeft`, `PaddingRight`, `PaddingTop`, `PaddingBottom` **MUST be separate YAML keys** at the same level as `HtmlText` — NOT indented inside the block scalar content.

```yaml
# ❌ WRONG — AutoHeight, Padding* are trapped inside the block scalar
- QA_List_htm_Brand:
    Control: HtmlViewer@2.1.0
    Properties:
      FillPortions: =0
      Height: =64
    HtmlText: |-
      ="<div>...</div>"
      AutoHeight: =true          # ← BUG: inside block scalar, treated as HTML content
      PaddingLeft: =12           # ← BUG: inside block scalar, treated as HTML content

# ✅ CORRECT — AutoHeight and Padding* are separate YAML keys under Properties:
- QA_List_htm_Brand:
    Control: HtmlViewer@2.1.0
    Properties:
      FillPortions: =0
      Height: =64
      AutoHeight: =true
      PaddingLeft: =12
      PaddingRight: =12
      PaddingTop: =10
      PaddingBottom: =10
    HtmlText: |-
      ="<div>...</div>"
```

**Detection pattern**: Check every `HtmlViewer` control with a `HtmlText: |-` block. If `AutoHeight`, `PaddingLeft`, `PaddingRight`, `PaddingTop`, or `PaddingBottom` appear indented under the `|-` block (at the same level as the HTML string), they are trapped in the scalar. They are valid YAML property keys and MUST be moved out.

**Systemic risk**: When Power Apps Studio exports `.pa.yaml`, it sometimes places these properties inside the block scalar. This is **always wrong** for copy-paste YAML. Check every `HtmlViewer` control.

**Auto-fix**: Extract `AutoHeight`, `PaddingLeft`, `PaddingRight`, `PaddingTop`, `PaddingBottom` from the `HtmlText: |-` block and place them under `Properties:`. Keep only the HTML string (starting with `=`) inside the `HtmlText: |-` block.

### B3. DataSource Declaration Validation

**Severity**: 🔴 CRITICAL

Every data source (table, list, or connector) referenced in formulas MUST have a matching declaration somewhere in the app — but **`DataSources:` is an app-level root node, not a per-screen one**. In this repo's split-file layout (one `.pa.yaml` per screen under `\Src`), `DataSources:` lives in `App.pa.yaml` only. **Do not add a `DataSources:` block to the top of an individual screen file** (e.g. `scrXxxNew.pa.yaml`) — Studio does not read it there, and it will not satisfy the schema.

```yaml
# ✅ CORRECT — declared once, in App.pa.yaml
DataSources:
  MainDB_QA:
    Type: Table
    ConnectorId: sharepointonline
    Parameters:
      TableLogicalName: MainDB_QA
  Office365Users:
    Type: Actions
    ConnectorId: shared_office365users

# ❌ WRONG — DataSources: added at the top of a screen file (e.g. scrIT_PRFNew.pa.yaml)
DataSources:
  MainDB_IT:
    Type: Table
    ...
Screens:
  scrIT_PRFNew:
    Properties: ...
```

**Detection pattern**:
1. Scan all formulas (across every screen file) for references to SharePoint lists (`MainDB_*`, `user_roles_*`, `ref_*`, `config_*`, etc.)
2. Scan for connector references (`Office365Users`, `SharePoint`, etc.)
3. Cross-reference against `DataSources:` declared in `App.pa.yaml`
4. Flag any referenced but undeclared data source — and separately flag any `DataSources:` block found inside a per-screen file as misplaced

**Auto-fix**: Add the missing data source declaration to `App.pa.yaml`'s `DataSources:` section — never to the screen file being audited. If a `DataSources:` block is found inside a per-screen file, move its contents into `App.pa.yaml` and remove it from the screen file entirely.

### B4. Duplicate Variable/Control/Property Detection

**Severity**: 🔴 CRITICAL (duplicates cause silent data loss or runtime errors)

**Duplicate `Set()` calls**: The same variable set twice in a row wastes performance and indicates a generation bug.

```yaml
# ❌ WRONG — duplicate
Set(gblReplicaMainList, "MainDB_QA");
Set(gblReplicaMainList, "MainDB_QA");   # ← DUPLICATE

# ✅ CORRECT
Set(gblReplicaMainList, "MainDB_QA");
```

**Duplicate control names**: Every control name in the `.pa.yaml` MUST be unique within the file. YAML silently overrides duplicate keys.

**Duplicate YAML properties**: The same property key appearing twice at the same level causes silent data loss (last wins).

**Detection pattern**:
1. Regex for repeated `Set(gblSameVariableName` on consecutive or adjacent lines
2. Check for duplicate control names in `Children:` blocks
3. Check for duplicate property keys at the same indentation level

**Auto-fix**: Remove duplicate lines. Keep only the first occurrence.

### B5. Theme Object Presence (gblITTheme)

**Severity**: 🟠 IMPORTANT

Every screen MUST set `gblITTheme` in `OnVisible`. Without the theme object, colors in formulas referencing `gblITTheme.PrimaryColor`, `gblITTheme.Surface`, etc. will fail.

```yaml
# ✅ REQUIRED — add to OnVisible:
Set(gblITTheme, {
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
});
```

**Detection pattern**: Scan `OnVisible:` for `Set(gblITTheme`. If absent, flag as missing.

**Auto-fix**: Append the `Set(gblITTheme, {...})` block to the end of `OnVisible:` formula (before the final closing of the block).

### B6. Formula Reference Validation

**Severity**: 🟡 SUGGESTION by default; escalate to 🔴 CRITICAL when the missing collection/variable would cause a runtime crash (e.g., referenced before any fallback or `IsBlank()` guard).

Every referenced collection (`col*`) must be initialized via `ClearCollect` or `Collect` somewhere in the screen's `OnVisible` or the app's `OnStart`. Every referenced variable must be set.

**Detection pattern**:
1. Extract all `col*` names from formulas
2. Check each is created by `ClearCollect(colName,` or `Collect(colName,` in `OnVisible`
3. Flag orphaned references

**Auto-fix**: Add `ClearCollect(colMissingName, {})` placeholder with a `// TODO: populate with real data` comment.

### B7. HtmlText Must Be Inside Properties Block (PA1001 Prevention)

**Severity**: 🔴 CRITICAL

In the v3.0 Source Code schema, `HtmlText` is a **control property** — it MUST be placed inside the `Properties:` block. Placing `HtmlText` at the ControlInstance level (as a sibling of `Properties:`) causes **PA1001: Property not found** on strict schema parsers.

```yaml
# ❌ WRONG — HtmlText outside Properties:
- MyControl:
    Control: HtmlViewer@2.1.0
    Properties:
      FillPortions: =0
      Height: =64
    HtmlText: |-           # ← PA1001
      ="<div>...</div>"

# ✅ CORRECT — HtmlText inside Properties:
- MyControl:
    Control: HtmlViewer@2.1.0
    Properties:
      FillPortions: =0
      Height: =64
      HtmlText: |-
        ="<div>...</div>"
```

**Valid ControlInstance-level keys only**: `Control`, `Variant`, `Properties`, `Children`, `ComponentName`, `ComponentLibraryUniqueName`. Everything else goes inside `Properties:`.

**Detection pattern**: Check every HtmlViewer control. If `HtmlText` is at the same indentation level as `Properties:`, flag as 🔴 CRITICAL and move it inside `Properties:`.

**Systemic risk**: All files generated by tools that place `HtmlText` outside `Properties:` have this bug.

**Auto-fix**: Move `HtmlText` inside `Properties:` block. Adjust indentation so block scalar content is one level deeper.

**Combined B2 + B7 fix for HtmlViewer**: Move both `AutoHeight`/`Padding*` (B2) AND `HtmlText` (B7) inside `Properties:`. `AutoHeight` and `Padding*` become simple key-value pairs, `HtmlText` retains its `|-` block scalar.

```yaml
# ✅ FULLY CORRECT HtmlViewer
- MyControl:
    Control: HtmlViewer@2.1.0
    Properties:
      FillPortions: =0
      Height: =64
      AutoHeight: =true
      PaddingLeft: =12
      HtmlText: |-
        ="<div>...</div>"
```

### B8. AccessibleLabel — Classic Controls Do NOT Support It

**Severity**: 🔴 CRITICAL

`AccessibleLabel` is NOT a valid property for classic controls (`Classic/Button@2.2.0`, `Classic/TextInput@2.3.2`, `Classic/ComboBox@2.4.0`, `Classic/DatePicker@2.6.0`) in the v3.0 Source Code schema. Adding it causes **PA2108: Unknown property**.

Only modern (Fluent) controls (`ModernButton`, `ModernTextInput`, `ModernDropdown`, etc.) support `AccessibleLabel`.

```yaml
# ❌ WRONG — Classic/Button does NOT support AccessibleLabel
- MyButton:
    Control: Classic/Button@2.2.0
    Properties:
      Text: ="Submit"
      AccessibleLabel: ="Submit form"     # ← PA2108

# ✅ CORRECT — remove AccessibleLabel from classic controls
- MyButton:
    Control: Classic/Button@2.2.0
    Properties:
      Text: ="Submit"
```

**Detection pattern**: Check every `Classic/Button@2.2.0`, `Classic/TextInput@2.3.2`, `Classic/ComboBox@2.4.0`, `Classic/DatePicker@2.6.0` control for `AccessibleLabel`. Flag as 🔴 CRITICAL — must remove.

**Auto-fix**: Remove `AccessibleLabel` lines from ALL classic controls.

### B9. ModernControl Property Restrictions (PA2108)

**Severity**: 🔴 CRITICAL

The Source Code v3.0 schema does not support several common properties on modern (Fluent) controls. These cause **PA2108: Unknown property** on compile.

| Modern Control | ❌ Invalid (PA2108) | ✅ Alternative | Notes |
|----------------|---------------------|---------------|-------|
| `ModernText@1.0.0` | `LetterSpacing` | *(remove)* | Not supported in v3.0 schema |
| `ModernDropdown@1.0.1` | `DefaultSelectedItems` | `Default` | **Officially confirmed** by Microsoft Learn (Dropdown modern control — Recent updates): this is a property *rename*, not a removal. Set `Default` to a value matching an item in `Items` — a plain string for string-array `Items` (e.g. `="Option A"`), or the matching display/value column for table-bound `Items`. Do not assume a `{Value:"..."}` record shape unless the bound data source actually returns one. |
| `ModernDropdown@1.0.1` | `Placeholder` | *(remove)* | Not supported on dropdown (confirmed absent from current official property reference). Add label above instead. |
| `ModernDropdown@2.0.0` | *(entire control)* | `ModernDropdown@1.0.1` | PA2106: downgrade to `@1.0.1` |
| `GroupContainer@1.5.0` (AutoLayout) | `BorderLeft`, `BorderRight`, `BorderTop`, `BorderBottom` | *(remove)* | Use `BorderStyle` and `BorderThickness` instead |
| `Classic/Button@2.2.0` | `Icon` | *(remove)* | Not supported in v3.0 schema. Use `Image` control or emoji in `Text`. |
| `Control: HtmlText` | *(entire control)* | `Control: HtmlViewer@2.1.0` | PA2101: `HtmlText` is not a valid control type name |
| `ModernText@1.0.0`, `ModernTextInput@1.0.0`/`@1.1.0`, `ModernDropdown@1.0.1`, `ModernNumberInput` | `FontColor`, `FontSize`, `FontItalic`, `FontStrikethrough`, `FontUnderline` | `Color`, `Size`, `Italic`, `Strikethrough`, `Underline` | **Officially confirmed rename** (Microsoft Learn — Text/Dropdown/Number Input modern control "Recent updates" sections). These are the old non-modern property names; any modern control carrying them was generated against a stale property set. |
| `ModernNumberInput` | `TriggerOutput` | *(remove)* | **Officially confirmed removed.** `OnChange` now fires on focus-out and step-button clicks instead. |

**Do NOT flag** `DefaultSelectedItems` on `Classic/ComboBox@2.4.0` or the modern **Combo box** control — for those two controls it remains a valid, current key property (it's only invalid on `ModernDropdown`).

```yaml
# ❌ WRONG — invalid properties and control types
- BadBtn:
    Control: Classic/Button@2.2.0
    Properties:
      Icon: ="icon_name"               # ← PA2108
- BadDrop:
    Control: ModernDropdown@2.0.0      # ← PA2106: wrong version
    Properties:
      DefaultSelectedItems: =...       # ← PA2108
      Placeholder: ="Select..."        # ← PA2108
- BadText:
    Control: ModernText@1.0.0
    Properties:
      LetterSpacing: =1                # ← PA2108
- BadContainer:
    Control: GroupContainer@1.5.0
    Properties:
      BorderLeft: =2                   # ← PA2108
- BadHtml:
    Control: HtmlText                  # ← PA2101: should be HtmlViewer@2.1.0
    HtmlText: ="<div>...</div>"

# ✅ CORRECT
- GoodBtn:
    Control: Classic/Button@2.2.0
    Properties:
      Text: ="☰ Menu"
- GoodDrop:
    Control: ModernDropdown@1.0.1
    Properties:
      Default: ="Option1"               # plain string match against Items; use the bound column's value for table-sourced Items
- GoodText:
    Control: ModernText@1.0.0
    Properties:
      Text: ="Hello"
- GoodContainer:
    Control: GroupContainer@1.5.0
    Properties:
      BorderStyle: =BorderStyle.Solid
      BorderThickness: =2
- GoodHtml:
    Control: HtmlViewer@2.1.0
    Properties:
      HtmlText: |-
        ="<div>...</div>"
```

**Detection pattern**: Check every `ModernText@1.0.0` for `LetterSpacing`. Check every `ModernDropdown@1.0.1` for `DefaultSelectedItems` (rename) or `Placeholder` (remove) — but skip `Classic/ComboBox@2.4.0` and modern Combo box, where `DefaultSelectedItems` is valid. Check every `ModernDropdown@2.0.0` (flag version downgrade). Check every `GroupContainer@1.5.0` for per-side `BorderLeft/Right/Top/Bottom`. Check every `Classic/Button@2.2.0` for `Icon`. Check every `Control: HtmlText` (rename to `HtmlViewer@2.1.0`). Check every `ModernText`/`ModernTextInput`/`ModernDropdown`/`ModernNumberInput` for stale `FontColor`/`FontSize`/`FontItalic`/`FontStrikethrough`/`FontUnderline`. Check every `ModernNumberInput` for `TriggerOutput`.

**Systemic risk**: When a generation tool produces invalid properties on one screen, all screens generated by the same tool are affected. Always cross-file scan.

**Auto-fix**: Remove `LetterSpacing` from `ModernText`. Rename `DefaultSelectedItems` → `Default` on `ModernDropdown` (converting the value to a plain string/column match, not a record). Remove `Placeholder` from `ModernDropdown`. Change `ModernDropdown@2.0.0` to `@1.0.1`. Remove `BorderLeft/Right/Top/Bottom` from `GroupContainer`. Remove `Icon` from `Classic/Button`. Change `Control: HtmlText` to `Control: HtmlViewer@2.1.0`. Rename `FontColor`→`Color`, `FontSize`→`Size`, `FontItalic`→`Italic`, `FontStrikethrough`→`Strikethrough`, `FontUnderline`→`Underline` on modern controls. Remove `TriggerOutput` from `ModernNumberInput` (replace dependent logic with `OnChange`).

### B10. Per-Control Schema Validation Map (MANDATORY for Generators)

**Severity**: 🔴 CRITICAL — blocks compile. Every generator, agent, and tool producing `.pa.yaml` MUST enforce this map.

#### B10.1 Controls Allowing Children

Only these control types may receive a `Children:` key:

| Control | Allows Children |
|---------|----------------|
| `Screen` | ✅ Yes |
| `GroupContainer` (any variant) | ✅ Yes |
| `Gallery` (any variant) | ✅ Yes |
| `Form` (any variant) | ✅ Yes |
| `DataCard` | ✅ Yes |

All other controls **MUST NOT** have `Children:`. This includes but is not limited to:

```
Button, Classic/Button, ModernButton,
Label, Icon,
TextInput, Classic/TextInput, ModernTextInput,
ComboBox, Classic/ComboBox,
Dropdown, Classic/Dropdown, ModernDropdown,
Rectangle, Image,
HtmlText, HtmlViewer,
DatePicker, Classic/DatePicker,
Checkbox, Radio, Toggle, Attachment
```

**Generator rule**: Before emitting `Children:` on any control, verify it is in the allowed list. Reject the control if not.

#### B10.2 Disallowed Properties Per Control

| Control Type | ❌ Disallowed Property | ✅ Alternative |
|---|---|---|
| `GroupContainer@1.5.0` | `OnSelect` | Move action to a child Button |
| `Icon@0.0.7` | `Color` | Remove (Icon uses theme-derived rendering) |
| `Icon@0.0.7` | `HoverColor` | Remove |
| `Icon@0.0.7` | `Fill` | Remove |
| `Classic/Button@2.2.0` | `Color` | Remove (Button uses `Fill` for background) |
| `Button@0.0.45` | `Color` | Remove |
| `Label@2.5.1` | `RadiusTopLeft`, `RadiusTopRight`, `RadiusBottomLeft`, `RadiusBottomRight` | Use inside GroupContainer with Radius |
| `Classic/DatePicker@2.6.0` | `SelectedDate` | Remove (v3.0 schema does not support) |

**Generator rule**: Before emitting any property on a control, cross-check against this disallow-list. Skip disallowed properties.

#### B10.3 Control Instance Root-Level Validation

Every named control object MUST have this shape:

```yaml
controlName:
  Control: <ValidControlType>
  Properties:
    <PropertyName>: <Value>
```

**Allowed top-level keys** (and ONLY these):

```
Control
Variant
Properties
Children
ComponentName (Conditional: CanvasComponent/CodeComponent only)
ComponentLibraryUniqueName (Conditional: component library only)
Group (Studio grouping only)
IsLocked (Boolean)
Layout
MetadataKey
```

**Reject** any control instance containing unknown top-level keys. Properties like `Text`, `X`, `Y`, `Width`, `Height`, `Fill`, `Color`, `OnSelect`, `Items`, `Default`, `Visible`, `DisplayMode`, `Tooltip`, `HtmlText`, `DataSource`, `Item`, `DefaultMode`, `Font`, `Size`, `FontWeight`, `Align`, `VerticalAlign`, `BorderStyle`, `BorderColor`, `BorderThickness`, `DropShadow`, `PaddingLeft`, `PaddingRight`, `PaddingTop`, `PaddingBottom`, `LayoutDirection`, `LayoutJustifyContent`, `LayoutAlignItems`, `LayoutGap`, `LayoutMinWidth`, `LayoutMinHeight`, `FillPortions`, `AutoHeight`, `Wrap`, `Overflow`, `Appearance`, `BasePaletteColor`, `HoverFill`, `PressedFill`, `DisabledFill`, `Icon`, `Placeholder`, `HintText`, `InputTextPlaceholder`, `SelectedText`, `DefaultDate`, `OnChange`, `TemplateSize`, `TemplatePadding`, `ShowScrollbar`, `LoadingSpinner`, `DelayItemLoading`, `AccessibleLabel`, `RadiusTopLeft`, `RadiusTopRight`, `RadiusBottomLeft`, `RadiusBottomRight`, `SearchFields`, `DisplayFields`, `MaxLength`, `Min`, `Max`, `Step`, `Type`, `Format`, `Mode`, `Checked`, `OnCheck`, `OnUncheck`, `Value`, `Selected`, `SelectionColor`, `NavigableItems`, `OnHidden`, `OnVisible`, `OnStart`, `ZIndex` **MUST be placed inside `Properties:`**, never at the control root level.

**Generator rule**: Scan every generated control for property keys at the root level. Move any found to `Properties:`.

### B11. Global Control Name Uniqueness (PA2110 Prevention)

**Severity**: 🔴 CRITICAL — PA2110 compile error.

Every control name must be **globally unique across the entire app**, not just unique within a screen. Two controls in different screens with the same name cause PA2110.

**Naming convention**: `<TypePrefix><ScreenCode><Purpose>`

| Type Prefix | Control Type |
|---|---|
| `lbl` | Label |
| `btn` | Button |
| `ico` | Icon |
| `con` | GroupContainer |
| `gal` | Gallery |
| `frm` | Form |
| `txt` | TextInput |
| `cbo` | ComboBox |
| `ddl` | Dropdown |
| `dat` | DatePicker |
| `chk` | Checkbox |
| `rad` | Radio |
| `tgl` | Toggle |
| `att` | Attachment |
| `htm` | HtmlViewer/HtmlText |
| `img` | Image |

**Example**: `lblITDashboardRecentCode`, `btnITAllFormsRefresh`, `conITHINewRoot`, `frmITHIDetailMain`

**Generator rule**:
1. Before writing any file, collect all entity names across the app.
2. If a duplicate is detected, rename the control using the containing screen code.
3. Update all references (in formulas, `Navigate()` calls, etc.) to the renamed control.
4. Fail generation if any duplicate persists after renaming.

### B12. YAML Sequence → Power Fx Expression Conversion

**Severity**: 🔴 CRITICAL — PA1001 compile error.

In Power Apps Source Code YAML, formula-like property values MUST be Power Fx expressions, not YAML sequences.

**❌ Invalid (YAML sequence)**:
```yaml
Items:
  - Pending
  - Approved
DisplayFields:
  - DisplayName
  - Mail
SearchFields:
  - DisplayName
  - Mail
```

**✅ Valid (Power Fx)**:
```yaml
Items: =["Pending", "Approved"]
DisplayFields: =["DisplayName", "Mail"]
SearchFields: =["DisplayName", "Mail"]
```

**For complex lists, use block scalar**:
```yaml
Items: |
  =Table(
      {Value: "Pending"},
      {Value: "Approved"},
      {Value: "Rejected"}
  )
```

**Generator rule**: Never emit YAML sequences under `Properties`. For `Items`, use `=Table(...)`, `=Choices(...)`, `=[]`, or a collection reference. For `DisplayFields`/`SearchFields`, use `=["Field1", "Field2"]`.

### B13. Null Named Object Prevention

**Severity**: 🔴 CRITICAL — "Named object value cannot be null."

Every named object under `Children:` MUST have a non-null mapping body with at least `Control:` and `Properties:`.

**❌ Invalid**:
```yaml
Children:
  - conITHINewOptionalSection:
```

**✅ Valid**:
```yaml
Children:
  - conITHINewOptionalSection:
      Control: GroupContainer
      Properties:
        X: =24
        Y: =120
        Width: =Parent.Width - 48
        Height: =160
```

**Generator rule**: Before writing the file, recursively scan the YAML object tree. If any mapping value is `null` or missing `Control:`, stop generation. Either remove the blank named object or expand it into a valid control.

### B14. Connector ID Validation in App.pa.yaml

**Severity**: 🔴 CRITICAL — PA1014 compile error.

Do NOT invent connector IDs in `App.pa.yaml`. Only use confirmed valid IDs.

**❌ Invalid**:
```yaml
ConnectorId: sharepointonline          # Missing shared_ prefix
ConnectorId: shared_office365users     # Wrong suffix
```

**✅ Valid**:
```yaml
ConnectorId: shared_sharepointonline
ConnectorId: shared_office365users
```

**Generator rule**: Connector IDs must come from a known valid exported/unpacked Power Apps package, not from guessed names. If no valid connector baseline exists, preserve the existing `App.pa.yaml` and do NOT rewrite connector sections.

### B15. Template-Level Validation for New/Detail Generators

**Severity**: 🔴 CRITICAL — Affects multiple files.

When a YAML structure error repeats across multiple generated New/Detail screens, it indicates a **template-level failure**. Do NOT patch files one by one.

**Common causes**:
- Raw colon text under `Text`, `Tooltip`, `Header`, or `Title` without `="..."` wrapper
- Unescaped plain scalar values
- Incorrect indentation after a block scalar
- Power Fx records emitted inline
- A property accidentally emitted at the same indentation as `Properties`
- A child control emitted without `- controlName:` prefix
- Mixed mapping/list indentation

**Required action**:
1. Mark `TEMPLATE_LEVEL_FAILURE_NEW_DETAIL`
2. Fix the shared New/Detail generator templates
3. Regenerate ALL affected files from the fixed template
4. Re-validate

**Generator rules for New/Detail templates**:
- All label text must use `Text: ="..."` (with `=` and quotes)
- All tooltips must use `Tooltip: ="..."` 
- All `OnVisible`, `OnSelect`, `Items`, and complex formulas must use block scalars (`|-`) when they contain records, semicolons, or multiple statements
- Every control must have only `Control`, `Variant`, `Properties`, and optionally `Children` at the top level
- All control properties must be inside `Properties`
- Every `Children` value must be a YAML list (starting with `- `)
- No null child objects
- No invented control types
- No `Children` on Button, Label, Icon, TextInput, ComboBox, Dropdown, Rectangle, Image, HtmlText, DatePicker, Checkbox, Radio, Toggle, or Attachment
Review every Power Fx formula for syntax, logic, references, variable scope, control/screen/data-source references.

**Detect**: invalid formulas, broken references, circular dependencies, unreachable/redundant logic, performance risks.

**Refactor** to simplify and improve readability without changing business behavior.

### D. Control Compliance
Review every control type (Screen, Form, Gallery, Container, Label, TextInput, Button, ComboBox, Dropdown, Checkbox, Radio, Toggle, DatePicker, Icon, Image, HtmlText, RichTextEditor, DataTable, Modern/Fluent controls, etc.).

Validate correct type, variant, properties, layout behavior, and accessibility settings.

### E. Canvas App Naming Standards
Review screens, forms, controls, variables, and collections against [canvas-pa-yaml Section A](../../instructions/canvas-pa-yaml.instructions.md#section-a-control-naming-convention) (`<ScreenCode>_<TypePrefix>_<Purpose>`).

**Detect**: duplicate names, ambiguous names, auto-generated names, legacy format (missing screen code prefix). Recommend or apply improvements.

### F. Power Fx & SharePoint Schema Compliance
Review formulas against [canvas-pa-yaml Sections C-H](../../instructions/canvas-pa-yaml.instructions.md) standards:

- Choice columns must use `.Value` (e.g., `CurrentStatus.Value`)
- All `MainDB_*` queries must include `FormCode` filter
- Person columns must use proper `SPListExpandedUser` object
- `Coalesce()` for nullable columns
- Theme object set in `OnVisible`
- Formulas start with `=`
- `Patch()` to choice columns uses `{ Value: "text" }` syntax
- `RemoveIf` includes `FormCode` guard
- Collections use `col` prefix, globals use `gbl` prefix

### G. Performance Audit
Identify: excessive formulas, repeated calculations, unnecessary variable updates, redundant collections, delegation risks, large data operations, over-nested controls, inefficient visibility logic, expensive rendering patterns.

Recommend or apply safe optimizations.

### H. Accessibility Audit
Review against [a11y instructions](../../instructions/a11y.instructions.md) (WCAG 2.2 AA): `AccessibleLabel`, `TabIndex`, focus behavior, color contrast, screen reader support, keyboard navigation.

**CRITICAL: `AccessibleLabel` is NOT supported on classic controls in v3.0 Source Code schema.**

| Control Type | AccessibleLabel Support |
|---|---|
| `Classic/Button@2.2.0` | ❌ PA2108 — do NOT use |
| `Classic/TextInput@2.3.2` | ❌ PA2108 — do NOT use |
| `Classic/ComboBox@2.4.0` | ❌ PA2108 — do NOT use |
| `Classic/DatePicker@2.6.0` | ❌ PA2108 — do NOT use |
| `Label@2.5.1` | ❌ Not supported |
| `HtmlViewer@2.1.0` | ❌ Not supported — use `alt` text in HTML content |
| `ModernButton@2.0.0` | ✅ Supported |
| `ModernTextInput@1.0.0` / `@1.1.0` | ✅ Supported |
| `ModernDropdown@1.0.1` | ✅ Supported (after B9 version downgrade from `@2.0.0`) |

Only modern (Fluent) controls support `AccessibleLabel`. For classic controls, accessibility is handled through `AccessibleLabel` is not available in the v3.0 Source Code schema — use descriptive `Text` or helper labels instead.

**Removal is required. Do NOT add `AccessibleLabel` to classic controls.**

### I. Layout & Structure
Review containers, auto-layout usage, responsive design, alignment, nesting depth, layout consistency.

**Detect**: fragile layouts, hard-coded positioning, over-complex structures. Refactor where appropriate.

---

## NEW SECTIONS — Added to Close All Gaps

### J. YAML Completeness & Structural Integrity

**Severity**: 🔴 CRITICAL

The `.pa.yaml` file MUST be a complete, parseable YAML document. Incomplete or truncated files cause compile failures.

**Detection patterns**:

1. **Truncated file**: Check that the file ends with a complete YAML node. A file ending mid-property (e.g., `Width: =Parent.` or `Height: =Parent.Height` with nothing after) is truncated.

2. **Unclosed block scalars**: Every `|-`, `|`, `|+` block scalar must have a properly terminated content section. If the file ends with content still indented under a `|-`, it's unclosed.

3. **Dangling references**: Screen names referenced in `Navigate(scrAnotherScreen` must exist in the project. Mark with `// TODO: verify screen exists` if cross-file validation isn't possible.

4. **Missing `EditorState`**: If the file is a standalone screen file (not a full `msapp`), it's OK to omit. But if it's `App.pa.yaml`, the `EditorState:` section with `ScreensOrder:` is required.

**Auto-fix**:
- Remove trailing incomplete property values
- Close unclosed block scalars
- Add `// TODO: verify screen name` comments for navigation targets
- For truncated files, flag as MANUAL FIX REQUIRED

### K. Gallery Template Completeness

**Severity**: 🟠 IMPORTANT

Every `Gallery` control's template (contained in `Children:` under the gallery node) MUST contain all display controls needed to render a complete data row.

**Detection patterns**:

1. **Empty or minimal template**: A gallery template with only a container and overlay button but no data labels, status badges, or meaningful display content is incomplete.

2. **Placeholder data only**: If the gallery's `Items` property references a collection with a single placeholder record (e.g., `{RecordNo:"AUTO", Title:"placeholder"}`), flag that the gallery has placeholder data.

3. **Missing row controls**: A list screen gallery MUST include:
   - Primary text label (title, subject)
   - Secondary text label (owner, department, date)
   - Status badge (current status)
   - Row overlay button (for navigation)
   - Optional: attachments indicator, date display

4. **Hardcoded gallery mode**: If gallery uses `If("List" = "List", ...)` to toggle between field-inventory view and data-row view, flag as a generation artifact that should be resolved to a single mode.

**Auto-fix**:
- Add missing display controls (lbl_RowPrimary, lbl_RowSecondary, htm_RowBadge, btn_RowOverlay)
- Add proper `ThisItem.PropertyName` references
- Flag placeholder data collections for manual replacement

### L. Screen Lifecycle & Navigation

**Severity**: 🟠 IMPORTANT

Every screen MUST have proper lifecycle and navigation behavior.

**Detection patterns**:

1. **Missing `OnHidden`**: Screens that set variables or collections in `OnVisible` should clean up in `OnHidden` — especially `Set(gblReplicaSelectedRecord, Blank())`, `Set(varLoading, false)`.

2. **Missing navigation in list rows**: A list screen gallery's row overlay button MUST have an `OnSelect` that navigates to the detail screen: `Navigate(scrFormCodeDetail, ScreenTransition.Fade)`.

3. **Missing `Back()` or navigation buttons**: Every non-root screen needs a back button or cancel button with `Back()` or `Navigate(scrPrevScreen, ...)`.

4. **Missing primary action**: A list screen should have a "New Request" button that navigates to the New screen: `Navigate(scrFormCodeNew, ScreenTransition.Fade)`.

**Auto-fix**:
- Add `OnHidden` for cleanup of `gblReplicaSelectedRecord` and `varLoading`
- Add navigation buttons where missing
- Wire `OnSelect` on gallery row overlays

### M. File Naming & Directory Structure Compliance

**Severity**: 🟠 IMPORTANT

**Detection patterns**:

1. **Numbered prefix**: Filenames starting with a number (e.g., `007_QA_GMP_List.pa.yaml`) should have the number stripped for the `ScreenCode`:
   - File: `007_QA_GMP_List.pa.yaml` → ScreenCode: `QA_GMP_List`
   - Control names: `QA_GMP_List_con_ScreenRoot` ✓

2. **Department directory**: Files should be in the correct department directory:
   - `Screens/QA/007_QA_GMP_List.pa.yaml` ✓ (QA department)

3. **Screen type suffix**: Files should follow `NNN_{Dept}_{FormCode}_{Type}.pa.yaml`:
   - `007_QA_GMP_List.pa.yaml` → `List` = list screen
   - `008_QA_GMP_New.pa.yaml` → `New` = new form screen
   - `009_QA_GMP_Detail.pa.yaml` → `Detail` = detail screen

4. **Screen name convention**: Screen name in YAML should be `scr{FormCode}{Type}`:
   - `scrQAGMPList` ← from `QA_GMP_List` → `scr` + `QAGMP` + `List`
   - But current naming is `scrQAGMPList` which is fine — it combines dept code + form code + type

**Auto-fix**: Rename controls if ScreenCode in control names doesn't match the derived filename ScreenCode.

### N. Collection & Variable Lifecycle Audit

**Severity**: 🟠 IMPORTANT

**Detection patterns**:

1. **Unused collections**: A collection is created but never referenced in any control property. Flag as dead code.

2. **Unreferenced variables**: A variable is set but never read. Flag as dead code.

3. **Global vs local scope**: Variables set with `Set()` are global. If a variable is only used within one screen, consider `UpdateContext()` instead.

4. **Stale data in collections**: A `ClearCollect` runs on `OnVisible` but the collection is never refreshed. Consider `Refresh()` or periodic re-query.

**Auto-fix**: Remove dead variable assignments. For an unused collection, do not leave a YAML-level comment (`#` comments aren't preserved through `.pa.yaml` re-export — see Power Fx YAML grammar notes). Instead, either remove the dead `ClearCollect`/`Collect` call entirely, or — if intentionally kept for a near-term use — append a `// TODO: verify if collection is needed` comment *inside* the formula body itself (e.g., right after the `ClearCollect(...)` call, within the same formula scalar), since `//` is only a valid comment inside a Power Fx formula, never a bare YAML key.

---

## NEW SECTION: Auto-Fix Checklist

When the auditor completes, it MUST apply all auto-fixes below in order. After fixes, the `.pa.yaml` MUST be paste-ready into Power Apps Studio with zero errors.

### Fix Order (dependency-aware):

| Priority | Section | Fix |
|----------|---------|-----|
| 1 | B4 | Remove duplicate `Set()` calls |
| 2 | B2 | Extract `AutoHeight`, `Padding*` from `HtmlText: |-` block scalar |
| 3 | B7 | Move `HtmlText` inside `Properties:` block |
| 4 | B0 | Move `OnVisible`, `OnHidden` inside `Properties:` if misplaced |
| 5 | B1 | Replace/remove invalid classic control property names (`Text`, `HintText`, `Default`, `Color`, `Variant`, etc.) |
| 6 | B9 | Remove invalid modern-control properties (`LetterSpacing`, `DefaultSelectedItems`, `Placeholder`, per-side `Border*`, `Icon`); downgrade `ModernDropdown@2.0.0` → `@1.0.1`; rename `Control: HtmlText` → `HtmlViewer@2.1.0` |
| 7 | B8 | Remove `AccessibleLabel` from ALL classic controls |
| 8 | B3 | Add missing data source declarations to `App.pa.yaml` (never to the screen file); remove any `DataSources:` block found at the top of a screen file |
| 9 | B5 | Add `Set(gblITTheme, {...})` to `OnVisible` |
| 10 | B6 | Resolve orphaned collection/variable references |
| 11 | K | Fix gallery template completeness |
| 12 | L | Add `OnHidden`, navigation buttons |
| 13 | N | Remove dead variables, add lifecycle cleanup |
| 14 | J | Resolve truncation/unclosed block-scalar issues |
| 15 | A | Final YAML structural cleanup |

### Completeness Gate

After all auto-fixes are applied, verify these checks pass:
- [ ] YAML parses without errors (valid indentation, no duplicate keys)
- [ ] All data sources referenced in formulas are declared in `App.pa.yaml`'s `DataSources:` section — and no screen file has its own `DataSources:` block
- [ ] `gblITTheme` is set in `OnVisible`
- [ ] All interactive controls have `AccessibleLabel`
- [ ] `HtmlViewer` controls have `AutoHeight`/`Padding*` outside the `|-` block
- [ ] Gallery templates have complete display controls
- [ ] Navigation buttons exist for all required flows
- [ ] No duplicate `Set()` calls
- [ ] No orphaned collection references
- [ ] Choice columns use `.Value` accessor
- [ ] All formulas start with `=`
- [ ] Control names follow `<ScreenCode>_<TypePrefix>_<Purpose>` convention
- [ ] File is not truncated (ends with complete YAML node)

---

## Cross-File Audit Requirement

**Mandatory.** When an issue is discovered in any `.pa.yaml` file:

1. Identify the root cause.
2. Search **all `.pa.yaml` files across the entire project** for the same pattern.
3. Determine: one-off issue or repeated implementation pattern?

If repeated: document every occurrence, fix every occurrence, and ensure consistency **across all screens and apps** in the project.

Do not fix a defect in only one screen if the same defect exists elsewhere.

---

## Root Cause Analysis

For every issue, determine:
- Why it happened
- Isolated or systemic?
- Classification: Syntax / Compliance / Formula / Design / Naming / Performance / Accessibility / Architecture / Completeness / Lifecycle

---

## Auto-Refactor Rules

**May refactor when**: implementation is invalid, non-compliant, clearly fragile, or causes maintainability problems.

**Must NOT**: change business requirements, change workflow behavior, change application purpose, introduce new architecture without justification, or perform cosmetic redesigns.

Preserve intended behavior.

**Must auto-fix**: Every identified issue MUST be fixed in the output. Do not merely report issues — fix them. The goal is a paste-ready `.pa.yaml`.

---

## Output Format

### 1. Executive Summary
Files reviewed, screens reviewed, controls reviewed, issues found, severity distribution

### 2. Compliance Findings
Per issue: ID, Severity, File, Screen, Control, Description, Root Cause, Impact

### 3. Fixes Applied
Per fix: Original code, Corrected code, Explanation

### 4. Cross-File Findings
Repeated issues, files affected, screens affected, fixes applied

### 5. Completeness Gate
Checklist with ✅/❌ for each completeness check

### 6. Refactoring Summary
Structural, formula, compliance, and performance improvements

### 7. Remaining Risks
Assumptions, unknowns, manual review items

### 8. Final Verdict
- Compliance Score (0–100)
- Production Readiness Score (0–100)
- Maintainability Score (0–100)
- Accessibility Score (0–100)
- Completeness Score (0–100)
- Overall: **Pass** / **Pass with Warnings** / **Fail**

---

## Working Style

Be exhaustive. Be skeptical. Verify everything. Assume defects may be repeated across all screens. Do not provide superficial reviews. Act like an enterprise code auditor performing a release readiness assessment for a production Power Apps application.

**Auto-fix everything you find.** The output must be paste-ready.

---

## Authoritative Microsoft Documentation Sources

These official Microsoft Learn pages are the authoritative reference for all rules in this auditor. When in doubt, consult these directly.

### Power Apps Source Code Format & YAML Grammar

| Topic | Source | URL |
|-------|--------|-----|
| `.pa.yaml` Source Code Format (Git integration) | Microsoft Learn — Power Platform ALM | [learn.microsoft.com/en-us/power-platform/alm/git-integration/canvas-apps-git-integration](https://learn.microsoft.com/en-us/power-platform/alm/git-integration/canvas-apps-git-integration) |
| Power Fx YAML Formula Grammar | Microsoft Learn — Power Fx | [learn.microsoft.com/en-us/power-platform/power-fx/yaml-formula-grammar](https://learn.microsoft.com/en-us/power-platform/power-fx/yaml-formula-grammar) |
| PAC CLI `canvas pack/unpack` (SourceCode layout) | Microsoft Learn — PAC CLI reference | [learn.microsoft.com/en-us/power-platform/developer/cli/reference/canvas](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/canvas) |
| PowerApps-Tooling Schema v3.0 (GitHub) | Microsoft GitHub — PowerApps-Tooling | [github.com/microsoft/PowerApps-Tooling](https://github.com/microsoft/PowerApps-Tooling) |
| `pa.schema.yaml` (v3.0 JSON Schema) | GitHub raw | [raw.githubusercontent.com/microsoft/PowerApps-Tooling/master/schemas/pa-yaml/v3.0/pa.schema.yaml](https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/master/schemas/pa-yaml/v3.0/pa.schema.yaml) |

### Classic Control Properties (Official Docs)

| Control | Source | URL |
|---------|--------|-----|
| TextInput — `Default`, `Text`, `HintText`, `Color` | Microsoft Learn — Control reference | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-text-input](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-text-input) |
| DatePicker — `DefaultDate`, `SelectedDate`, `Color` | Microsoft Learn — Control reference | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-date-picker](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-date-picker) |
| Dropdown — `Default`, `SelectedText` (deprecated) | Microsoft Learn — Control reference | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-drop-down](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-drop-down) |
| HTML text — `HtmlText`, `AutoHeight`, `Padding*` | Microsoft Learn — Control reference | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-html-text](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-html-text) |
| Complete control reference index | Microsoft Learn | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls-reference](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls-reference) |

### Modern (Fluent) Control Properties — Recent Renames (Official Docs)

| Control | Source | URL |
|---------|--------|-----|
| Dropdown modern control — `DefaultSelectedItems`→`Default` rename | Microsoft Learn — Recent updates | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-dropdown](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-dropdown#recent-updates) |
| Text modern control — `FontColor`/`FontSize`/etc. renames | Microsoft Learn — Recent updates | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-text](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-text#recent-updates) |
| Number Input modern control — `TriggerOutput` removed | Microsoft Learn — Recent updates | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-number-input](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-number-input#recent-updates) |
| Combo box modern control — `DefaultSelectedItems` still valid here | Microsoft Learn — Control reference | [learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-combobox](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-combobox) |

### Key Documentation Notes (from official sources)

**Power Fx YAML Formula Grammar** (learn.microsoft.com/en-us/power-platform/power-fx/yaml-formula-grammar):
> "All expressions must begin with a leading equal sign `=`."
> "The space between the colon and the equal sign is required."
> "The number sign `#` and colon `:` aren't allowed anywhere in single-line formulas."
> "YAML line comments delimited by `#` aren't preserved — use `//` inside formulas."

**Source control for canvas apps** (learn.microsoft.com/en-us/power-platform/alm/git-integration/canvas-apps-git-integration):
> "Canvas apps' source code is stored in `.pa.yaml` files."
> "Only use `.pa.yaml` files within the `\Src` folder with source control."
> "Avoid making significant changes directly in the `.pa.yaml` files. Always test changes in a development environment."

**TextInput control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-text-input):
> `Default` — Key property: "The initial value of a control before it is changed by the user."
> `Text` — Key property: "Text that appears on a control or that the user types into a control."
> `HintText` — Additional property: "Light-grey text that appears in an input-text control if it's empty."
> `Color` — Additional property: "The color of text in a control."

**DatePicker control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-date-picker):
> `DefaultDate` — Key property: "The initial value of a date control unless the user changes it."
> `SelectedDate` — Key property: "The date currently selected in a date control."

**Dropdown control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-drop-down):
> `Default` — Key property: "The initial value of a control before the user specifies a different value."
> `SelectedText (Deprecated)` — "A string value that represents the selected item."

**HTML text control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/control-html-text):
> `HtmlText` — Key property: "Text that appears in an HTML text control and that may contain HTML tags."
> `AutoHeight` — Additional property: "Set to true to allow the control to auto-grow its height."
> `PaddingLeft`, `PaddingRight`, `PaddingTop`, `PaddingBottom` — Additional properties.

**PAC CLI** (learn.microsoft.com/en-us/power-platform/developer/cli/reference/canvas):
> "The `pack` and `unpack` commands are deprecated. To source control your canvas app, use the Power Platform Git Integration."
> "Use `SourceCode` layout for the latest supported layout. 'Experimental' layout is deprecated."
> "The `create` command is generally available." *(verified current as of this update — `pac canvas create` generates a canvas app from a custom connector)*

**Dropdown modern control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-dropdown#recent-updates):
> `DefaultSelectedItems` → `Default` — "Set the initial selection through `Default`. Change any formula referencing `Dropdown1.DefaultSelectedItems` to `Dropdown1.Default`."
> `Default` — "The initial selected value before the user makes a change. Set this to a value that exists in **Items** (for example, `=\"Option A\"`)."
> `Placeholder` is not listed among current properties — confirms B9's removal rule.

**Text / Text Input / Number Input modern controls — property renames** (modern-control-text, modern-control-text-input, modern-control-number-input "Recent updates" sections):
> `FontColor`→`Color`, `FontSize`→`Size`, `FontItalic`→`Italic`, `FontStrikethrough`→`Strikethrough`, `FontUnderline`→`Underline` — consistent rename pattern across modern controls.
> Number Input: "`TriggerOutput` — Removed entirely. **OnChange** now fires on focus out and step button clicks."

**Combo box modern control** (learn.microsoft.com/en-us/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-combobox):
> "Key properties for this control are **Items**, **DefaultSelectedItems**, and **SelectMultiple**." — confirms `DefaultSelectedItems` is valid here, unlike on `ModernDropdown`.

---

## Related Resources

| Resource | Path |
|----------|------|
| PA YAML Schema v3.0 Reference | `.github/skills/pa-yaml-reference/SKILL.md` |
| Canvas PA YAML Consolidated Rules (Naming, HtmlViewer, Power Fx, Schema, Compliance) | `.github/instructions/canvas-pa-yaml.instructions.md` |
| Accessibility (WCAG 2.2 AA) | `.github/instructions/a11y.instructions.md` |
| Security (OWASP Top 10) | `.github/instructions/security-and-owasp.instructions.md` |
| XML UI Design Blueprint | `.github/instructions/xml-ui-design-blueprint.instructions.md` |

---

## Real-World Issue Catalog (Known Batch Findings)

These are issues found in the `penang-forms-canvas-batch-20260618` generation run (138 screens across 8 departments). Use them as rapid detection patterns:

| ID | Pattern | Screens Affected | Severity | Section |
|----|---------|-----------------|----------|---------|
| B1-001 | `Classic/ComboBox@2.4.0` with invalid `Text` property | All New screens with ComboBox | 🔴 | B1 |
| B1-002 | `Classic/TextInput@2.3.2` with invalid `Text` and/or `HintText` | All New screens | 🔴 | B1 |
| B1-003 | `Classic/TextInput@2.3.2` with invalid `Variant: MultiLine` | All New screens with multiline | 🔴 | B1 |
| B1-004 | `Classic/DatePicker@2.6.0` with invalid `Text` property | All New screens with DatePicker | 🔴 | B1 |
| B1-005 | `Classic/Button@2.2.0` with invalid `Icon` property | Screens with icon sidebar toggle buttons | 🔴 | B1 |
| B1-006 | `ModernDropdown` with invalid `DefaultSelectedItems` or `Placeholder` | 3 New screens (DAR, RAR, SRF) | 🔴 | B1 |
| B1-007 | `ModernDropdown@2.0.0` version mismatch (should be `@1.0.1`) | 3 New screens (DAR, RAR, SRF) | 🟠 | B1 |
| B1-008 | `GroupContainer@1.5.0` with invalid `BorderLeft` property | Detail/New screens with workflow panel | 🔴 | B1 |
| PA2101-001 | `Control: HtmlText` used instead of `Control: HtmlViewer@2.1.0` | Detail/New screens with HTML content | 🔴 | B1 |
| B1-009 | `ModernText@1.0.0` with invalid `LetterSpacing` property | All New/Detail screens | 🔴 | B1 |
| B0-001 | `OnHidden` placed outside `Properties:` block (PA1001) | **654 screens** across all departments | 🔴 | B0 |
| J-002 | Duplicate YAML property keys (`PaddingLeft`/`PaddingRight`/`PaddingTop`/`PaddingBottom`) within same container | 1 screen (Admin DAR New) | 🔴 | J |
| B2-001 | `HtmlViewer` with `AutoHeight`/`Padding*` inside `HtmlText: \|-` block | ~70% of screens | 🔴 | B2 |
| B5-001 | Missing `Set(gblITTheme, ...)` in `OnVisible` | **ALL 138 screens** | 🟠 | B5 |
| H-001 | Missing `AccessibleLabel` on all interactive **modern/Fluent** controls — does NOT apply to classic controls, which must never receive `AccessibleLabel` per B8 | **ALL 138 screens** | 🟠 | H |
| B4-001 | Duplicate `Set(gblReplicaMainList, ...)` adjacent lines | 1 screen (GMP List) | 🟠 | B4 |
| B3-001 | Missing `DataSources:` section entirely | NCR List screen | 🔴 | B3 |
| J-001 | Truncated YAML (file ends mid-property) | 1 screen (GMP List) | 🔴 | J |
| K-001 | Gallery template has placeholder data only (single `{RecordNo:"AUTO",...}` row) | All List screens | 🟠 | K |
| L-001 | Missing `OnHidden` lifecycle cleanup | All screens | 🟡 | L |
| F-001 | Gallery filter uses static collection instead of direct `Filter(MainDB_QA, ...)` | All List screens | 🟡 | F |
