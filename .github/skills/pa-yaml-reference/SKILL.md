---
name: pa-yaml-reference
description: |
  Complete Power Apps .pa.yaml Schema v3.0 compliance reference — all first-party
  classic & modern controls, Power Fx enums, YAML grammar rules, Component/PCF
  schema, DataSources config, Git/ALM guidance, and PAC CLI commands for Canvas
  App screen creation in the IOI Domino-to-M365 migration.
applyTo: '**/*.pa.yaml'
user-invocable: false
---

# Power Apps .pa.yaml Complete Compliance Reference

Schema v3.0 · All Controls & Versions · Full Enum Reference · PCF/Component Schema · ALM Guidance

> **Before writing or editing any `.pa.yaml` screen, also apply the rules in [pa-yaml-compliance-auditor](../pa-yaml-compliance-auditor/SKILL.md)** (sections B0–B9): screen-property placement, classic-control invalid properties, HtmlViewer block-scalar placement, DataSource declarations, modern-control property renames (`DefaultSelectedItems`→`Default` on `ModernDropdown`, `FontColor`→`Color` etc.), and the `AccessibleLabel` support matrix. This reference describes the schema's shape; that skill describes which shapes actually compile. Treat its checklist as a gate before considering newly authored YAML done.
>
> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the companion spec for screen-level dimensions, typography, color, layout, responsive rules, validation patterns, people integration, HtmlViewer rules, and PAC CLI commands. Use this reference for per-control schema; use the Screen Spec for screen-level design.

## 1. Schema Overview

The `.pa.yaml` format (Schema v3.0) is the only active, source-controllable format for Power Apps canvas apps. Power Fx is the expression language embedded inside YAML property values.

**Official schema:** https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/refs/heads/master/schemas/pa-yaml/v3.0/pa.schema.yaml

**VS Code JSON schema (IntelliSense):** https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/master/docs/pa.yaml-schema.json

### 1.1 Root Structure

| Root Node | Required? | Description |
|-----------|-----------|-------------|
| `App` | Yes | App-level properties. StartScreen, BackEnabled, Theme, etc. |
| `Screens` | Yes | Unordered map of screens. Each screen has Properties + Children. |
| `ComponentDefinitions` | No | Canvas or Command component definitions with custom properties. |
| `DataSources` | No | Table (Dataverse/SharePoint) or Actions (connector) references. |
| `EditorState` | No | ScreensOrder and ComponentDefinitionsOrder for Studio navigation. |

### 1.2 Schema Version History

| Format | File Ext | Status | Notes |
|--------|----------|--------|-------|
| Source Code (v3.0) | `*.pa.yaml` | **ACTIVE** | Use for all new work. Supports Git integration. |
| Experimental | `*.fx.yaml` | RETIRED | Used by `pac canvas unpack/pack` — deprecated. |
| Early Preview | (none) | RETIRED | Code view preview format. Cannot paste back. |

## 2. Control Instance Schema

Every control in a screen's Children array follows this structure:

```yaml
[ControlName]:
  Control: [ControlTypeId]       # Required — the control type
  Variant: [VariantName]         # Optional — alters defaults/layout
  Properties:                    # Optional
    [PropertyName]: =[PowerFxExpr]
  Children:                      # Optional — container/gallery/form controls only
    - [ChildControlName]:
        Control: [TypeId]
```

> **Control and Variant do NOT accept Power Fx expressions.** They are static string identifiers only.

### 2.1 ControlTypeId Naming Pattern

The schema validates ControlTypeIds against: `^([A-Z][a-zA-Z0-9]*/)?[A-Z][a-zA-Z0-9]*(@\d+\.\d+\.\d+)?$`

| Pattern Part | Meaning | Example |
|---|---|---|
| `[Namespace]/` | Optional namespace prefix | `MyOrg/CustomButton` |
| `[TypeName]` | PascalCase control name | `Button`, `Gallery`, `ModernTextInput` |
| `@x.y.z` | Optional version pin | `Button@2.0.0`, `ModernText@1.0.0` |

### 2.2 Disallowed & Not-Yet-Supported TypeIds

| TypeId | Category | Reason |
|--------|----------|--------|
| `AppInfo` | Disallowed | Reserved internal App metadata node |
| `HostControl` | Disallowed | Reserved for host embedding |
| `Screen` | Disallowed | Cannot be instanced as a child control |
| `AppTest` / `TestCase` / `TestSuite` | Disallowed | Test Engine only |
| `CommandComponent` | Not yet supported | Future roadmap item |
| `DataComponent` | Not yet supported | Future roadmap item |
| `FunctionComponent` | Not yet supported | Future roadmap item |

## 3. First-Party Classic Controls

### 3.1 Input Controls

| TypeId | Variant(s) | Key Properties |
|--------|-----------|----------------|
| `TextInput` | (none) | Text, Default, Mode (SingleLine\|Multiline\|Password), MaxLength, OnChange, OnSelect |
| `Button` | (none) | Text, OnSelect, Fill, Color, DisplayMode, HoverFill, PressedFill |
| `CheckBox` | (none) | Default, Value, Text, OnCheck, OnUncheck, CheckboxSize |
| `Toggle` | (none) | Default, Value, TrueText, FalseText, TrueFill, FalseFill, OnCheck, OnUncheck |
| `Slider` | horizontal / vertical | Min, Max, Default, Value, Step, Layout, RailFill, HandleFill |
| `Rating` | (none) | Default, Value, Max, RatingFill, UnselectedFill, OnChange |
| `DatePicker` | (none) | SelectedDate, DefaultDate, Format, Language, OnChange |
| `Dropdown` | (none) | Items, Selected, SelectedText, Default, OnChange, DisplayMode |
| `ComboBox` | (none) | Items, SelectedItems, SelectMultiple, IsSearchable, DisplayFields, OnChange |
| `ListBox` | (none) | Items, SelectedItems, SelectMultiple, OnChange |
| `Radio` | horizontal / vertical | Items, Selected, Default, OnChange, Layout |
| `Camera` | (none) | StreamRate, OnStream, OnSelect, Photo, Stream |
| `Microphone` | (none) | Mic, OnStop, Audio |
| `PenInput` | (none) | OnSelect, Image, Mode, Color, Thickness |
| `AddPicture` | (none) | OnSelect, Media, MaxAttachments, AllowedFileTypes, MaxAttachmentSize |

### 3.2 Display Controls

| TypeId | Variant(s) | Key Properties |
|--------|-----------|----------------|
| `Label` | (none) | Text, Color, Size, FontWeight, Align, VerticalAlign, Wrap, AutoHeight, Overflow |
| `Image` | (none) | Image, ImagePosition (Fill\|Fit\|Stretch\|Tile\|Center), Fill, OnSelect |
| `Icon` | (none) | Icon, Color, Fill, OnSelect, Size (fixed set of named icons) |
| `Rectangle` | (none) | Fill, BorderColor, BorderThickness, BorderStyle, RadiusTopLeft, etc. |
| `Circle` | (none) | Fill, BorderColor, BorderThickness, BorderStyle |
| `Triangle` | (none) | Fill, BorderColor, Rotation |
| `HTMLText` | (none) | HtmlText, AutoHeight, PaddingLeft, PaddingTop |
| `RichTextEditor` | (none) | Default, HtmlText, OnChange, DelayOutput |
| `Video` | (none) | Media, Controls, Autostart, Loop, Volume, OnEnd |
| `Audio` | (none) | Media, Controls, Autostart, Loop, OnEnd |
| `Timer` | (none) | Duration, Start, Repeat, AutoStart, OnTimerEnd, OnTimerStart |
| `PDFViewer` | (none) | Document, Password, CurrentPage, PageCount, ShowControls |
| `PowerBITile` | (none) | WorkspaceId, DashboardId, TileId, TileUrl |

### 3.3 Gallery Control & Variants

| Variant Name | Layout | Notes |
|---|---|---|
| `galleryVertical` | Vertical scroll | Standard portrait list — most common |
| `galleryHorizontal` | Horizontal scroll | Landscape card strip |
| `galleryFlexibleHeight` | Variable height rows | Items resize to content — portrait only |
| `galleryVerticalBlankFlexible` | Blank vertical flexible | Blank template, flexible height variant |

**Gallery key properties:**

| Property | Type | Notes |
|----------|------|-------|
| `Items` | Table formula | Data source or collection |
| `Layout` | Layout enum | `Layout.Vertical` \| `Layout.Horizontal` \| `Layout.Table` |
| `TemplateSize` | Number | Height (vertical) or width (horizontal) of each item |
| `TemplatePadding` | Number | Gap between items |
| `DelayItemLoading` | Boolean | Defer item load for performance |
| `LoadingSpinner` | LoadingSpinner enum | `None` \| `Controls` \| `Data` |
| `AllItemsCount` | Number (read-only) | Total items in data source (not just loaded) |
| `ShowNavigation` | Boolean | Show prev/next navigation arrows |
| `OnSelect` | Behavior | Fires when gallery item is tapped/clicked |

### 3.4 Container & Layout Controls

| TypeId | Variant | Purpose & Key Properties |
|--------|---------|--------------------------|
| `GroupContainer` | `manualLayoutContainer` | X/Y manual layout. Children use absolute positioning. |
| `GroupContainer` | `horizontalAutoLayoutContainer` | Flex row. LayoutGap, PaddingLeft/Right, AlignItems, JustifyContent. |
| `GroupContainer` | `verticalAutoLayoutContainer` | Flex column. LayoutGap, PaddingTop/Bottom, AlignItems. |
| `Container` | (none) | Simple container. Width, Height, Fill, Padding*. |
| `Form` | (none) | Edit form. DataSource, DefaultMode, Item, OnSuccess, OnFailure, OnReset. |
| `DisplayForm` | (none) | Display-only form. DataSource, Item. |
| `DataCard` | (none) | Form field card. DataField, DisplayName, Required, Default, ErrorMessage. |

### 3.5 Navigation & Utility Controls

| TypeId | Variant(s) | Key Properties |
|--------|-----------|----------------|
| `TabList` | (none) | Items, SelectedTabIndex, OnChange |
| `Attachments` | (none) | DataSource, Item, MaxAttachments, AllowedFileTypes, MaxTotalSize, OnAddFile |
| `BarcodeReader` | (none) | OnScan, BarcodeType, Text, ScanRate |
| `Map` | (none) | Items, Latitude, Longitude, Zoom, OnMapClick, ClusterRadius |
| `AddressInput` | (none) | Value, OnAddressSelect, Language, Country |
| `ColumnChart` | (none) | Items, NumberOfSeries, Series, XAngle, YAxisMax, YAxisMin, YAxisNumberType |
| `LineChart` | (none) | Items, NumberOfSeries, Series, XAngle, YAxisMax, YAxisMin, YAxisNumberType |
| `PieChart` | (none) | Items, NumberOfSeries, Series, ShowLabels, Colors |

## 4. Modern (Fluent UI) Controls

Modern controls use the `ModernXxx` TypeId and support version pinning with `@`. They use the Fluent Design System and theme engine.

### 4.1 Modern Control TypeIds & Versions

| TypeId | Current Version | Feb 2026 Update? |
|--------|----------------|-------------------|
| `ModernButton` | 2.0.0 | Yes |
| `ModernText` | 1.0.0 | Yes |
| `ModernTextInput` | 1.0.0 | Yes |
| `ModernNumberInput` | 1.0.0 | Yes |
| `ModernDropdown` | 2.0.0 | Yes |
| `ModernComboBox` | 2.0.0 | Yes |
| `ModernDatePicker` | 1.0.0 | Yes |
| `ModernRadioGroup` | 1.0.0 | Yes |
| `ModernTabList` | 2.0.0 | Yes |
| `ModernLink` | 1.0.0 | Yes |
| `ModernIcon` | 2.0.0 | Yes |
| `ModernInfoButton` | 1.0.0 | Yes |
| `ModernSlider` | 2.0.0 | Yes |
| `ModernToggle` | 1.0.0 | No |
| `ModernCheckbox` | 1.0.0 | No |
| `ModernBadge` | 1.0.0 | No |
| `ModernProgressBar` | 1.0.0 | No |
| `ModernSpinner` | 1.0.0 | No |
| `ModernDialog` | 1.0.0 | No |

### 4.2 Modern Control YAML Usage

```yaml
# Modern Button (v2)
SubmitBtn:
  Control: ModernButton@2.0.0
  Properties:
    Text: ="Submit NCR"
    Appearance: =ButtonType.Primary
    Icon: =Icon.Send
    OnSelect: =SubmitForm(frmNCR)
    AccessibleLabel: ="Submit NCR form"

# Modern Text Input (v1)
txtNCRNumber:
  Control: ModernTextInput@1.0.0
  Properties:
    Placeholder: ="Enter NCR Number"
    Type: =TextInputType.SingleLine
    TriggerOutput: =TriggerOutput.FocusOut
    Required: =true
    ValidationState: =ValidationState.None
    AccessibleLabel: ="NCR Number"

# Modern Dropdown (v2)
ddDepartment:
  Control: ModernDropdown@2.0.0
  Properties:
    Items: =colDepartments
    ItemDisplayText: =ThisItem.DeptName
    Appearance: =Appearance.FilledDarker
    ValidationState: =If(IsBlank(ddDepartment.Selected), ValidationState.Error, ValidationState.None)
```

## 5. Complete Enum Reference

Power Fx enums must be typed exactly — plain strings cause warnings from February 2026 onwards for modern controls.

### 5.1 DisplayMode Enum

| Enum Value | Description | Common Use |
|---|---|---|
| `DisplayMode.Edit` | Fully interactive — user can change value | Default for inputs in Edit form |
| `DisplayMode.View` | Read-only — shows value, not editable | Display form fields, locked fields |
| `DisplayMode.Disabled` | Greyed out — visually disabled | Conditional business rules |

```powerfx
DisplayMode: =If(gblIsReadOnly, DisplayMode.View, DisplayMode.Edit)
```

### 5.2 FormMode Enum

| Enum Value | Integer | Description |
|---|---|---|
| `FormMode.Edit` | 0 | Edit an existing record |
| `FormMode.New` | 1 | Create a new record |
| `FormMode.View` | 2 | Read-only view of a record |

### 5.3 ScreenTransition Enum

| Enum Value | Effect |
|---|---|
| `ScreenTransition.None` | Instant switch, no animation (fastest, default) |
| `ScreenTransition.Cover` | New screen slides in from the right over the current |
| `ScreenTransition.CoverRight` | New screen slides in from the left |
| `ScreenTransition.UnCover` | Current screen slides away to reveal new screen (right) |
| `ScreenTransition.UnCoverRight` | Current slides away to the right |
| `ScreenTransition.Fade` | Cross-fade between screens |

### 5.4 NotificationType Enum

| Enum Value | Banner Style | Typical Use |
|---|---|---|
| `NotificationType.Success` | Green check icon | Record saved, workflow triggered |
| `NotificationType.Error` | Red X icon | Save failed, validation error |
| `NotificationType.Warning` | Yellow triangle icon | Partial success, soft warning |
| `NotificationType.Information` | Blue info icon | Status update, informational (default) |

```powerfx
Notify("NCR submitted successfully.", NotificationType.Success, 3000)
```

### 5.5 Layout Enum (Gallery)

`Layout.Vertical` | `Layout.Horizontal` | `Layout.Table`

### 5.6 LoadingSpinner Enum (Gallery)

`LoadingSpinner.None` | `LoadingSpinner.Controls` | `LoadingSpinner.Data`

### 5.7 Modern Control Enums (Feb 2026)

**Align** (Text, TextInput, NumberInput, Link, TabList, DatePicker, ComboBox):
`Align.Left` | `Align.Center` | `Align.Right` | `Align.Justify`

**VerticalAlign** (Text, Link):
`VerticalAlign.Top` | `VerticalAlign.Middle` | `VerticalAlign.Bottom`

**FontWeight** (Text, TextInput, NumberInput, Link, TabList, Radio, ComboBox, DatePicker, InfoButton):
`FontWeight.Bold` | `FontWeight.Semibold` | `FontWeight.Normal` | `FontWeight.Lighter`
> ⚠️ `FontWeight.Medium` was removed in Feb 2026 and auto-maps to `FontWeight.Normal`.

**ValidationState** (DatePicker, TextInput, NumberInput, ComboBox, Dropdown, Radio):
`ValidationState.None` | `ValidationState.Error`
> 📌 Only `None` and `Error` exist. There is no `ValidationState.Valid` or `ValidationState.Success`.

**Appearance** (DatePicker, TextInput, NumberInput, ComboBox, Dropdown):
`Appearance.Outline` | `Appearance.Filled` | `Appearance.FilledDarker` | `Appearance.Underline`

**ButtonType / Button Appearance** (ModernButton):
`ButtonType.Primary` | `ButtonType.Standard` | `ButtonType.Subtle`

### 5.8 Property Rename Table (Previous → Feb 2026)

| Old Name | New Name | Affected Controls |
|----------|----------|-------------------|
| `FontColor` | `Color` | Text, Link, InfoButton, Radio, TextInput, TabList, NumberInput, DatePicker, ComboBox, Button |
| `FontSize` | `Size` | Same as above + Dropdown |
| `FontItalic` | `Italic` | Text, Link, InfoButton, Radio, TextInput, TabList, DatePicker, ComboBox, Button |
| `FontStrikethrough` | `Strikethrough` | Text, Link, InfoButton, Radio, TextInput, DatePicker, ComboBox, Button |
| `FontUnderline` | `Underline` | Text, Link, InfoButton, Radio, TextInput, DatePicker, ComboBox, Button |
| `Weight` | `FontWeight` | Text only |
| `BorderRadius` | `RadiusTopLeft`, `RadiusTopRight`, `RadiusBottomLeft`, `RadiusBottomRight` | All controls with borders |
| `DefaultSelectedItems` | `Default` | Dropdown |
| `Value` | `Default` | Slider |
| `Layout` | `LayoutDirection` | Slider |
| `Style` | `IconStyle` | Icon |

## 6. Component & PCF (Code Component) Schemas

### 6.1 CanvasComponent Instance

```yaml
[InstanceName]:
  Control: CanvasComponent
  ComponentName: [ComponentDefinition-name]       # required
  ComponentLibraryUniqueName: [lib_Name]          # required if from a library
  Properties:                                     # custom input properties
    InputText: ="Hello"
```

**ComponentLibraryUniqueName pattern:** `^([a-z][a-z0-9]{1,7})_(\S.{0,63})$`
Format: `publisherPrefix_LibraryName` (e.g. `ioi_SharedComponents`)
> 📌 Cannot contain `. \ / : * ? " < > |` characters.

### 6.2 CodeComponent (PCF) Instance

```yaml
[InstanceName]:
  Control: CodeComponent
  ComponentName: [PCF-ComponentName]     # required
  Properties:
    [bound-property]: =[PowerFxExpr]
```

**PCF ComponentName format:** `([publisherPrefix]_)?([JS-Namespace].)+([JS-ClassName])([GUID])?`
Examples: `ioi_IOIComponents.NCRStatusBadge`, `contoso_SampleNamespace.SampleComponent`

> ⚠️ Apps containing PCF controls cannot have their `.pa.yaml` edited directly in Git.

### 6.3 ComponentDefinition Schema

```yaml
ComponentDefinitions:
  NCRStatusBadge:
    DefinitionType: CanvasComponent
    Description: "Displays NCR status with colour coding"
    AllowCustomization: false
    AccessAppScope: false
    CustomProperties:
      StatusText:
        PropertyKind: Input
        DataType: Text
        Description: "NCR status string"
        Default: ="Open"
      StatusColor:
        PropertyKind: Output
        DataType: Color
        Description: "Computed colour for status"
    Properties:
      Fill: =RGBA(255,255,255,1)
      Height: =40
      Width: =200
    Children:
      - lblStatus:
          Control: Label
          Properties:
            Text: =Parent.StatusText
```

### 6.4 Custom Property Kinds

| PropertyKind | Direction | Requires | Description |
|---|---|---|---|
| `Input` | App → Component | DataType | Value set in app, consumed by component |
| `Output` | Component → App | DataType | Value computed by component, read by app |
| `InputFunction` | App → Component | ReturnType | Callable function; formula defined in app |
| `OutputFunction` | Component → App | ReturnType | Callable function; formula defined in component |
| `Event` | Component fires → App | ReturnType | Component triggers event; app defines handler |
| `Action` | Callable (side effects) | ReturnType | Like OutputFunction but can change state |

### 6.5 pfx-data-type Values

| DataType Value | Description | Example Formula |
|---|---|---|
| `Text` | String value | `="Open NCR"` |
| `Number` | Numeric (float) | `=42` |
| `Boolean` | True/false | `=true` |
| `Date` | Date without time | `=Today()` |
| `DateTime` | Date with time | `=Now()` |
| `Color` | RGBA color value | `=RGBA(0,120,212,1)` |
| `Record` | Single record | `=LookUp(ioi_ncr, ioi_ncrid = varID)` |
| `Table` | Table of records | `=Filter(ioi_ncr, Status="Open")` |
| `Image` | Image/binary data | `=Camera1.Photo` |
| `Currency` | Currency float | `=123.45` |
| `Screen` | Screen reference | `=NCRDetailScreen` |
| `Hyperlink` | URL text | `="https://portal.ioi.com"` |
| `GUID` | Globally unique identifier | `=GUID()` |
| `Void` | No return value (behavior only) | (no output expected) |

## 7. Power Fx YAML Grammar Rules

### 7.1 Formula Prefix Rule

All Power Fx formulas **must** start with `=` (equals sign). Static values have no prefix.

| Type | Syntax | Example |
|------|--------|---------|
| Static string | No prefix | `Text: Hello World` |
| Static number | No prefix | `Width: 300` |
| Power Fx formula | `=` prefix | `Width: =Parent.Width - 40` |
| Power Fx string | `=` prefix + quotes | `Text: ="NCR - " & varTitle` |

### 7.2 Single-Line Formula Rules

```yaml
Visible: =true
X: =Parent.Width / 2
Color: =RGBA(0, 120, 212, 1)
```

| Rule | Detail |
|------|--------|
| Space after colon required | `Text: =...` is valid. `Text:=...` is **INVALID**. |
| `#` is forbidden in single-line | YAML interprets `#` as comment. Use multiline. |
| `:` is forbidden in single-line | YAML interprets `:` as key separator. Use multiline. |
| No YAML single-quote escaping | Use multiline instead of wrapping in single quotes. |
| No backslash escaping | Use multiline for strings needing escape characters. |
| Comments use `//` | `//` Power Fx comment is valid inside a formula. |

### 7.3 Multiline Formula Rules

Use `|` (or `|+` or `|-`) when a formula spans lines or contains `:` or `#`:

```yaml
Items: |=Filter(
    MainDB_HR,
    FormType = "MCL",
    (varTab = "all" || CurrentStatus = varTab)
  )
OnSelect: |=Set(gblID, ThisItem.ID);
  Navigate(MCL_Detail, Fade)
```

> 📌 All lines in a block must be indented at least one space from the first line. Only `|`, `|+`, `|-` are produced on export.

### 7.4 YAML Compatibility Pitfalls

| Situation | Error | Fix |
|-----------|-------|-----|
| `#` in single-line string | YAML treats as comment | Use multiline `\|` |
| `:` in single-line string | YAML treats as new mapping key | Use multiline `\|` |
| Same property name twice | YAML silently overrides — data loss | Error thrown; use unique names |
| YAML `#` comments in source | Not preserved on round-trip | Use Power Fx `//` or `/* */` |

### 7.5 Comments in Power Fx

YAML `#` comments are **not preserved** on round-trip through Power Apps Studio. Use Power Fx native comment syntax **inside** the formula:

```yaml
DefaultStart: |-    =// input property, customizable default
    Now()
OnSelect: |-
    =// Set the flag and navigate
    Set(varInit, true);
    Navigate(Screen1, Fade)
```

| Comment Style | Syntax | Preserved on Round-Trip? |
|---|---|---|
| Power Fx line comment | `// comment` | Yes |
| Power Fx block comment | `/* comment */` | Yes |
| YAML line comment | `# comment` | **No** |

## 8. DataSource Configuration

### 8.1 Table (Dataverse)

```yaml
DataSources:
  ioi_ncr:
    Type: Table
    Parameters:
      TableLogicalName: ioi_ncr
```

### 8.2 Actions (Connectors)

```yaml
DataSources:
  Office365Users:
    Type: Actions
    ConnectorId: shared_office365users
  SharePoint:
    Type: Actions
    ConnectorId: shared_sharepointonline
```

### 8.3 Common Connector IDs

| Service | ConnectorId |
|---------|-------------|
| Office 365 Users | `shared_office365users` |
| SharePoint Online | `shared_sharepointonline` |
| Outlook / Office 365 Outlook | `shared_office365` |
| Microsoft Teams | `shared_teams` |
| Azure AD | `shared_azuread` |
| Dataverse (legacy) | `shared_commondataserviceforapps` |
| Power Automate (Flow) | `shared_flowmanagement` |
| Approvals | `shared_approvals` |

## 9. File Structure, Git & ALM Compliance

### 9.1 Required Folder Layout

```
\Src\
  App.pa.yaml                    ← App-level properties only
  NCRNewFormScreen.pa.yaml       ← One file per screen
  NCRListScreen.pa.yaml
  \Component\
    NCRStatusBadge.pa.yaml       ← One file per component
    SiteHeader.pa.yaml
```

> ⚠️ Only `*.pa.yaml` files in `\Src\` are valid for source control. All JSON files inside `.msapp` are unstable and must **NOT** be committed.

### 9.2 EditorState — Screen Order Compliance

```yaml
EditorState:
  ScreensOrder:
    - NCRListScreen
    - NCRNewFormScreen
    - NCRDetailScreen
  ComponentDefinitionsOrder:
    - NCRStatusBadge
    - SiteHeader
```

### 9.3 Git Integration Rules

| Rule | Detail |
|------|--------|
| Publish before commit | Changes only available in Git after app is published in Studio. |
| Minor edits only | Minor YAML edits OK in repo. Significant changes must go through Studio. |
| No PCF editing in Git | Apps with CodeComponent controls cannot have `.pa.yaml` edited in the repo. |
| Resolve conflicts carefully | Merge conflicts in `.pa.yaml` can corrupt the app. Use visual diff tools. |
| Unique control names | All control names must be globally unique across all screens in the app. |
| Source = published state | The committed `.pa.yaml` always reflects the last published version. |

### 9.4 ALM — Solution Structure for IOI

| Solution | Components | Notes |
|----------|-----------|-------|
| IOI_Core | Dataverse tables, Choices, Security Roles, Environment Variables, Connection References | Import this first to UAT/PROD |
| IOI_Apps | Canvas Apps, Power Automate Flows | Import after IOI_Core |

### 9.5 PAC CLI Commands

```powershell
# Authenticate to environment
pac auth create --url https://org.crm.dynamics.com

# List canvas apps in current environment
pac canvas list

# Download & extract .pa.yaml source
pac canvas download --msapp app.msapp -d ./Src
```

#### .msapp Pack/Unpack (SourceCode layout)

> ⚠️ **Important per Microsoft docs**: `pac canvas pack/unpack` commands are deprecated. Use [Power Platform Git Integration](https://learn.microsoft.com/power-platform/alm/git-integration/canvas-apps-git-integration) for source control. Pack/unpack is still useful for template-based .msapp creation.

**.msapp is a ZIP archive** — can be manually extracted with:
```powershell
Expand-Archive -Path "app.msapp" -DestinationPath "./extracted"
```
Only `\Src\*.pa.yaml` files are source code. JSON files elsewhere are unstable between save/load cycles.

**SourceCode layout structure** (from `unpack --layout SourceCode`):
```
msapp-template/
  ├── Src/
  │   ├── App.pa.yaml
  │   ├── EditorState.pa.yaml
  │   ├── [ScreenName].pa.yaml
  │   └── Component/
  │       └── [ComponentName].pa.yaml
  └── [AppName].msapr          # Binary metadata archive
```

**Unpack:**
```powershell
pac canvas unpack --msapp HelloWorld.msapp --sources ./MySrc --layout SourceCode
```

**Pack — requires previously-unpacked template:**
```powershell
# Step 1: Unpack an existing validated .msapp as template
pac canvas unpack --msapp ValidatedApp.msapp --sources ./template --layout SourceCode

# Step 2: Replace screen .pa.yaml files in ./template/Src/
# NOTE: Keep component .pa.yaml files intact

# Step 3: Pack back to .msapp
pac canvas pack --sources ./template --msapp newapp.msapp --layout SourceCode --overwrite
```

> **Critical**: The `--sources` directory must contain ONLY a `Src/` folder and `.msapr` file. Extra folders (Assets, Connections, DataSources, etc. from Experimental layout) cause errors. Use `--disable-load-from-yaml` to skip YAML parsing during pack (useful if PA Studio has not yet validated the YAML).

**Solution export (preferred for ALM):**
```powershell
pac solution export --path ./IOI_Core.zip --name IOI_Core

# Export as managed for UAT/PROD
pac solution export --managed --path ./prod.zip
```

**Solution import:**
```powershell
pac solution import --path ./IOI_Core.zip
```

### 9.6 VS Code Setup

Add to `settings.json` for schema validation + IntelliSense:

```json
{
  "yaml.schemas": {
    "https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/master/docs/pa.yaml-schema.json": "*.pa.yaml"
  }
}
```

Place `# powerfxlanguage` at the top of any `.pa.yaml` file to enable Power Fx syntax highlighting.

**Required VS Code extensions:**
- **YAML** (by Red Hat) — schema-based validation and IntelliSense
- **YAML Embedded Languages** — Power Fx syntax highlighting in formulas
- **Power Platform Tools** (by Microsoft) — PAC CLI integration, deploy from VS Code

---

*Sources: Microsoft Learn (learn.microsoft.com/power-apps), PowerApps-Tooling GitHub (github.com/microsoft/PowerApps-Tooling), github/awesome-copilot Power Apps YAML Guide, Matthew Devaney Power Apps Standards (matthewdevaney.com), Power Apps 911 (powerapps911.com)*
