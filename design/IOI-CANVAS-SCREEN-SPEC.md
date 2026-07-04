# IOI Canvas App Screen Requirement Specification

> **Bridging Stitch Designs → Pixel-Perfect Canvas App YAML**
> Based on 200+ Stitch design artifacts across 7 departments, 4 screen types, and 17 production Canvas apps.

---

## 1. Canvas Dimension Baseline

| Source | Aspect Ratio | Canvas Assumption | Use Case |
|--------|-------------|-------------------|----------|
| Stitch 16:9 desktop | ~16:9 | **1366 × 768** | Default — all Stitch designs |
| Tablet portrait | ~3:4 | 768 × 1024 | Responsive variant |
| Mobile | ~9:16 | 640 × 1136 | Phone variant |

> **All Stitch designs in this project use 1366 × 768 as the baseline.** Every screen starts from this assumption.

---

## 2. Layout Architecture

### 2.1 Screen Shell Structure

Every screen follows this nesting hierarchy:

```
Screen (1366 × 768, Fill=#F8FAFC)
  ├── LeftNav (width=194-224, X=0, Y=0, Height=756)
  │   ├── SiteBadge (logo + site name)
  │   ├── NavGallery (FillPortions=1, TemplateSize=48)
  │   └── NavFooter (Help, Feedback, Settings)
  ├── TopBar (X=200, Y=6, Width=1146-1160, Height=42)
  │   ├── Breadcrumb/NavLinks
  │   ├── SearchBar
  │   └── Profile/Avatar + Notifications
  ├── TitleArea (X=220-240, Y=58, Width=860-1100, Height=60)
  │   ├── PageTitle (24px bold)
  │   └── Subtitle/Description (12px)
  ├── ContentArea (X=220-240, Y=130, fills remainder)
  │   ├── KPIRow (4 cards in horizontal layout)
  │   ├── TabBar (horizontal filter tabs)
  │   ├── CardSection (white card with 8px radius)
  │   │   ├── SectionHeader (icon + title + border-bottom)
  │   │   └── FieldsGrid (2-4 column layout)
  │   └── ActionBar (Save Draft + Submit)
  └── RightPanel (Width=320, contextual)
      ├── WorkflowTimeline (stepper)
      ├── Attachments (drop zone)
      └── InternalNotes (comments)
```

### 2.2 Critical Layout Dimensions

| Region | X | Y | Width | Height | Notes |
|--------|---|--:|------:|-------:|--------|
| Screen | 0 | 0 | 1366 | 768 | Default viewport |
| Left Nav | 0 | 0 | **194-224** | 756-762 | Fixed width |
| Top Bar | 200 | 6 | 1146-1160 | **42** | Subtle bottom border |
| Page Title | 220 | 58 | 860-1100 | 60 | Flexible width |
| Main Content | 220 | 130 | 720-1126 | ~496 | Fills to bottom |
| Right Panel | 1046 | 130 | 300-320 | ~622 | Contextual sidebar |
| Action Bar | 220 | 650 | 1126 | 80-100 | Bottom actions |

### 2.3 Spacing System

| Token | Value | Usage |
|-------|-------|-------|
| `--space-xs` | 4px | Stack compact, icon margins |
| `--space-sm` | 8px | Element gap, button padding |
| `--space-md` | 12px | Field-to-field gap |
| `--space-lg` | 16px | Card padding, section padding |
| `--space-xl` | 20px | Card inner padding |
| `--space-2xl` | 24px | Section margin |
| `--space-3xl` | 32px | Page section separator |
| `--side-padding` | 22px | Content left/right padding |
| `--top-padding` | 18px | Content top padding |

---

## 3. Typography System

### 3.1 Font Family

| Context | Font | PA YAML Value |
|---------|------|-------------|
| Classic controls | Segoe UI | `Font: ="Segoe UI"` or `Font: =Font.'Segoe UI'` |
| Modern controls | Segoe UI (Fluent) | `Font: ="Segoe UI"` |

### 3.2 Stitch Font → Canvas Size Mapping Table

**From Stitch CSS px → Classic Control Size:**

| Stitch CSS px | Design Role | Classic PA Size | Classic Line Ht | Min Container Ht |
|:-------------:|-------------|:---------------:|:---------------:|:----------------:|
| 10–11px | Badge, captions, metadata | 9 | 14.4px | 26 |
| 12px | Table cells, helper text, status | 10 | 16px | 28 |
| 13–14px | Body text, form labels, buttons | 11 | 17.6px | 30 |
| 15–16px | Emphasized labels, card titles | 12 | 19.2px | 32 |
| 17–18px | Section subheadings | 13 | 20.8px | 32 |
| 20–24px | Page headings, major titles | 16 | 25.6px | 40 |
| 28–32px | Hero/display text | 20 | 32px | 44 |

**From Stitch CSS px → Modern (Fluent) Control Size:**

| Stitch CSS px | Design Role | Modern PA Size | Modern Line Ht | Min Container Ht |
|:-------------:|-------------|:--------------:|:--------------:|:----------------:|
| 10px | Captions, hints | 10 | 14px | — |
| 11–12px | Secondary labels | 11 | 15.4px | — |
| 13–14px | Body text, form labels | **13** | 18.2px | — |
| 15–16px | Card headers, section titles | 14 | 19.6px | — |
| 18–20px | Page headings | 16 | 22.4px | — |
| 22–24px | Major headings | 18 | 25.2px | — |

### 3.3 Design Typography Decoder

| Text Element | Stitch CSS | Classic PA Size | FontWeight | Color |
|-------------|:----------:|:---------------:|------------|-------|
| Page title (h1) | 24px/32px | 18 (classic) / 18 (modern) | Semibold (700) | `#111827` / `gblTheme.TextPrimary` |
| Section title (h2) | 17-18px | 13 (classic) / 16 (modern) | Semibold (600) | `#0F172A` / `gblTheme.TextPrimary` |
| Card title | 15px | 12 (classic) / 14 (modern) | Semibold (600) | `#0F172A` / `gblTheme.TextPrimary` |
| Body text | 14px | 11 (classic) / 13 (modern) | Normal (400) | `#334155` / `gblTheme.TextPrimary` |
| Form label | 12px | 10 (classic) / 12 (modern) | Semibold (600) | `#475569` / `gblTheme.TextSecondary` |
| Badge text | 10-11px | 9 (classic) / 10 (modern) | Bold (700) | Per status |
| Metadata | 11-12px | 9 (classic) / 10 (modern) | Normal (400) | `#64748B` / `gblTheme.TextSecondary` |
| Button text | 14px | 11 (classic) / 14 (modern btn) | Semibold (600) | Per button type |
| Tab label | 12px | 10 (classic) / 12 (modern) | Semibold (600) | Active=`Primary`, Inactive=`#64748B` |

### 3.4 PA YAML Font Properties Reference

```yaml
# Classic Label — full typography control
lbl_PageTitle:
  Control: Label@2.5.1
  Properties:
    Text: ="New Scheduled Waste Transfer Note"
    Size: =18           # Classic size 18 = 24px CSS
    FontWeight: =FontWeight.Semibold   # or FontWeight.Bold
    Color: =gblTheme.TextPrimary       # RGBA(15,23,42,1)
    Font: =Font.'Segoe UI'             # or Font.'Lato Black'
    Align: =Align.Left
    VerticalAlign: =VerticalAlign.Middle
    Wrap: =true
    AutoHeight: =true

# Modern Text — Fluent typography
lbl_PageTitleModern:
  Control: ModernText@1.0.0
  Properties:
    Text: ="New Scheduled Waste Transfer Note"
    Size: =18           # Modern size 18 = 18px CSS
    FontWeight: =FontWeight.Semibold
    Color: =gblTheme.TextPrimary
    Font: ="Segoe UI"
    Align: =Align.Left
    VerticalAlign: =VerticalAlign.Middle
    Wrap: =true
```

---

## 4. Color System

### 4.1 IOI Enterprise Palette (from Stitch designs)

| Token | Hex | RGBA | Usage |
|-------|-----|------|-------|
| `--bg` | `#F8FAFC` | RGBA(248,250,252,1) | Screen background |
| `--surface` | `#FFFFFF` | RGBA(255,255,255,1) | Cards, containers |
| `--border` | `#CBD5E1` | RGBA(203,213,225,1) | Outlines, dividers |
| `--border-light` | `#E2E8F0` | RGBA(226,232,240,1) | Subtle dividers |
| `--primary` | `#003D6B` / `#005FAA` / `#0C4A6E` | RGBA(12,74,110,1) | Headers, primary CTAs |
| `--primary-light` | `#D3E3FF` | RGBA(211,227,255,1) | Active nav highlight |
| `--accent` | `#2563EB` | RGBA(37,99,235,1) | Links, secondary CTAs |
| `--success` | `#16A34A` | RGBA(22,163,74,1) | Approved, green status |
| `--warning` | `#D97706` | RGBA(217,119,6,1) | Pending, Draft, amber |
| `--danger` | `#DC2626` | RGBA(220,38,38,1) | Rejected, red status |
| `--text-primary` | `#0F172A` | RGBA(15,23,42,1) | Body, headings |
| `--text-secondary` | `#475569` | RGBA(71,85,101,1) | Labels, captions |
| `--text-muted` | `#64748B` | RGBA(100,116,139,1) | Metadata |
| `--soft-blue` | `#E0F2FE` | RGBA(224,242,254,1) | Info backgrounds |
| `--surface-low` | `#F1F5F9` | RGBA(241,245,249,1) | Light hover states |

### 4.2 Theme Object (Power Fx)

Every screen MUST set `gblITTheme` in `OnVisible`:

```yaml
OnVisible: |-
  =Set(gblITTheme, {
    PrimaryColor: RGBA(12, 74, 110, 1),
    SecondaryColor: RGBA(15, 118, 110, 1),
    AccentColor: RGBA(37, 99, 235, 1),
    LightBg: RGBA(248, 250, 252, 1),
    Surface: RGBA(255, 255, 255, 1),
    SuccessColor: RGBA(22, 163, 74, 1),
    WarningColor: RGBA(217, 119, 6, 1),
    DangerColor: RGBA(220, 38, 38, 1),
    TextPrimary: RGBA(15, 23, 42, 1),
    TextSecondary: RGBA(71, 85, 105, 1),
    BorderColor: RGBA(203, 213, 225, 1),
    SoftBlue: RGBA(224, 242, 254, 1),
    PrimaryContainer: RGBA(12, 74, 110, 1),
    SurfaceContainerLow: RGBA(241, 245, 249, 1),
    SurfaceContainerHigh: RGBA(226, 232, 240, 1),
    StatusDraft: RGBA(217, 119, 6, 1),
    StatusApproved: RGBA(22, 163, 74, 1),
    StatusRejected: RGBA(220, 38, 38, 1),
    StatusPending: RGBA(37, 99, 235, 1)
  })
```

---

## 5. Container Strategy

### 5.1 When to Use AutoLayout vs ManualLayout

| Layout Pattern | Container Variant | When to Use |
|---------------|-------------------|-------------|
| Flex row | `AutoLayout`, `LayoutDirection.Horizontal` | Header bars, button rows, KPI cards row |
| Flex column | `AutoLayout`, `LayoutDirection.Vertical` | Sidebar, form sections, stacked cards |
| Exact pixel positions | `ManualLayout` | Legacy screens, precise coordinate matching |
| Mixed (row in column) | Nested AutoLayouts | Most real screens — outer=Vertical, inner=Horizontal |

### 5.2 AutoLayout YAML Template

```yaml
con_SectionRoot:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Vertical
    LayoutGap: =16
    PaddingLeft: =16
    PaddingRight: =16
    PaddingTop: =16
    PaddingBottom: =16
    Width: =Parent.Width
    Height: =Parent.Height
    Fill: =RGBA(255,255,255,1)
    DropShadow: =DropShadow.None
    RadiusTopLeft: =8
    RadiusTopRight: =8
    RadiusBottomLeft: =8
    RadiusBottomRight: =8
    LayoutMinHeight: =0
    LayoutMinWidth: =0
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =1
    LayoutMode: =LayoutMode.Fixed
```

### 5.3 Critical Layout Property Rules

| Property | Rule | Example |
|----------|------|---------|
| `LayoutMinWidth` | **MUST** be set on every control. Default 250 causes overflow. | `LayoutMinWidth: =0` |
| `LayoutMinHeight` | **MUST** be set on every control. Default 100 causes overflow. | `LayoutMinHeight: =0` |
| `AlignInContainer` | Use `Stretch` for children that should fill parent width | `AlignInContainer: =AlignInContainer.Stretch` |
| `FillPortions` | Use for flex grow. `=1` fills remaining space | `FillPortions: =1` |
| `DropShadow` | Always set explicitly | `DropShadow: =DropShadow.None` |
| `RadiusTopLeft` etc. | Set all 4 corners individually on card containers | `RadiusTopLeft: =8` |
| `LayoutMode` | Fixed (explicit size) or Auto (content-adapting) | `LayoutMode: =LayoutMode.Fixed` |

---

## 6. Control Property Reference (Complete per Control)

### 6.1 GroupContainer (Card / Section)

| Property | Type | Stitch Equivalent | Notes |
|----------|------|-------------------|-------|
| `Control` | string | — | `GroupContainer@1.5.0` |
| `Variant` | enum | — | `AutoLayout` or `ManualLayout` |
| `LayoutDirection` | enum | flex-direction | `Horizontal` / `Vertical` |
| `LayoutGap` | number | gap | Matches Stitch gap in px |
| `Padding*` | number | padding | Left/Top/Right/Bottom |
| `Fill` | color | background-color | RGBA format |
| `Width` | number | width | Default: 1366 full |
| `Height` | number | height | Number or formula |
| `BorderColor` | color | border-color | Card border |
| `BorderThickness` | number | border-width | Typically 0 or 1 |
| `RadiusTopLeft` | number | border-radius | Cards: 8px |
| `DropShadow` | enum | box-shadow | `None` / `Level1`-`Level5` |
| `LayoutMinWidth` | number | min-width | **Must set = 0** |
| `LayoutMinHeight` | number | min-height | **Must set = 0** |
| `LayoutMode` | enum | — | `Fixed` or `Auto` |

### 6.2 Label / ModernText

| Classic Property | Modern Property | Stitch CSS | Recommended Value |
|-----------------|-----------------|------------|-------------------|
| `Text` | `Text` | text content | String formula |
| `Size` | `Size` | font-size | See font table above |
| `FontWeight` | `FontWeight` | font-weight | `Semibold`, `Bold`, `Normal` |
| `Color` | `Color` | color | `gblTheme.TextPrimary` |
| `Font` | `Font` | font-family | `Font.'Segoe UI'` or `="Segoe UI"` |
| `Align` | `Align` | text-align | `Left` / `Center` / `Right` |
| `VerticalAlign` | `VerticalAlign` | vertical-align | `Middle` / `Top` / `Bottom` |
| `Wrap` | `Wrap` | white-space | `true` |
| `AutoHeight` | — | height: auto | `true` |
| — | `Italic` | font-style | `false` |
| — | `Strikethrough` | text-decoration | `false` |
| — | `Underline` | text-decoration | `false` |

### 6.3 Button / ModernButton

| Classic Property | Modern Property | Stitch CSS | Recommended Value |
|-----------------|-----------------|------------|-------------------|
| `Text` | `Text` | button text | String formula |
| `OnSelect` | `OnSelect` | onclick | Navigation or Patch |
| `DisplayMode` | `DisplayMode` | — | `Edit` / `Disabled` / `View` |
| `Fill` | — | background | Per button type |
| `Color` | — | color | Per button type |
| — | `Appearance` | button style | `ButtonType.Primary` / `.Secondary` / `.Subtle` |
| — | `Icon` | icon | Icon names (Send, Add, Delete) |
| `Height` | `Height` | height | 36 (standard) or 40 (large) |
| `Width` | `Width` | width | Auto or fixed |

### 6.4 TextInput / ModernTextInput

| Classic Property | Modern Property | Stitch CSS | Recommended Value |
|-----------------|-----------------|------------|-------------------|
| `Default` | `Default` | input value | SharePoint column |
| `Mode` | — | type=text | `SingleLine` / `Multiline` / `Password` |
| — | `Type` | type | `TextInputType.SingleLine` / `.Multiline` |
| — | `Placeholder` | placeholder | Descriptive hint text |
| — | `Appearance` | border-style | `Appearance.Outline` |
| — | `TriggerOutput` | — | `TriggerOutput.Delayed` (form) / `.FocusOut` |
| `Height` | `Height` | height | **40** (standard) |
| `Font` | — | font-family | `Font.'Segoe UI'` |
| — | `Required` | required | `true` / `false` |
| — | `ValidationState` | — | `ValidationState.None` / `.Error` |

### 6.5 Dropdown / ModernDropdown

| Classic Property | Modern Property | Stitch CSS | Recommended Value |
|-----------------|-----------------|------------|-------------------|
| `Items` | `Items` | select options | SharePoint Choice list |
| `Selected` | `Default` | selected | Default value |
| — | `ItemDisplayText` | option text | `ThisItem.Value` |
| — | `Appearance` | border | `Appearance.FilledDarker` |
| — | `ValidationState` | — | Validation formula |
| `Height` | `Height` | height | **40** (standard) |

### 6.6 ComboBox / ModernComboBox

| Classic Property | Modern Property | Usage |
|-----------------|-----------------|-------|
| `Items` | `Items` | Data source or collection |
| `SelectedItems` | `Default` | Pre-selected value |
| `SelectMultiple` | — | `true` / `false` |
| `IsSearchable` | — | `true` |
| `DisplayFields` | — | `["Value"]` |

### 6.7 Gallery (Data List / Grid)

| Property | Value | Notes |
|----------|-------|-------|
| `Control` | `Gallery@2.15.0` | Classic gallery |
| `Variant` | `galleryVertical` | Standard list |
| `Items` | Filter formula | Data source with FormCode filter |
| `TemplateSize` | =48-72 | Item height in px |
| `TemplatePadding` | =8-12 | Gap between items |
| `Layout` | `Layout.Vertical` | Row direction |
| `WrapCount` | =1-4 | Columns in grid |
| `FillPortions` | =1 | Let parent control height |
| `ShowScrollbar` | =true | Scroll when overflow |
| `DelayItemLoading` | =true | Performance |
| `LoadingSpinner` | `LoadingSpinner.None` | Or Controls/Data |
| `BorderColor` | RGBA | Match theme |
| `LayoutMinHeight` | =0 | Prevent overflow |
| `LayoutMinWidth` | =0 | Prevent overflow |

### 6.8 HtmlViewer (Rich Display)

| Property | Value | Notes |
|----------|-------|-------|
| `Control` | `HtmlViewer@2.1.0` | Use for rich read-only |
| `AutoHeight` | =false | Fixed height for layout |
| `PaddingLeft/Right/Top/Bottom` | =0 | Remove default padding |
| `HtmlText` | Formula with inline CSS | Full HTML string |

### 6.9 Image

| Property | Value | Notes |
|----------|-------|-------|
| `Image` | Formula | `Logo` from resources or URL |
| `ImagePosition` | `ImagePosition.Fit` | Or Fill, Stretch, Tile |
| `Width` | Number | Match Stitch img |
| `Height` | Number | Match Stitch img |

### 6.10 Icon / ModernIcon

| Classic Property | Modern Property | Value |
|-----------------|-----------------|-------|
| `Icon` | — | `Icon.Search` / `Icon.Add` / `Icon.Delete` |
| — | `IconStyle` | `IconStyle.Filled` / `.Regular` |
| — | `Icon` | Icon name constant |
| `Color` | `Color` | Theme color |
| `Size` | — | 16-32 |

### 6.11 Status Badge Pattern

```yaml
lbl_StatusBadge:
  Control: Label@2.5.1
  Properties:
    Text: =ThisItem.CurrentStatus.Value
    Size: =9
    FontWeight: =FontWeight.Bold
    Color: =Switch(ThisItem.CurrentStatus.Value,
      "Approved", RGBA(22,163,74,1),
      "Rejected", RGBA(220,38,38,1),
      "Pending", RGBA(37,99,235,1),
      "Draft", RGBA(217,119,6,1),
      RGBA(100,116,139,1))
    Fill: =Switch(ThisItem.CurrentStatus.Value,
      "Approved", RGBA(240,253,244,1),
      "Rejected", RGBA(254,242,242,1),
      "Pending", RGBA(239,246,255,1),
      "Draft", RGBA(255,247,237,1),
      RGBA(248,250,252,1))
    RadiusTopLeft: =12
    RadiusTopRight: =12
    RadiusBottomLeft: =12
    RadiusBottomRight: =12
    PaddingLeft: =10
    PaddingRight: =10
    PaddingTop: =4
    PaddingBottom: =4
    AutoHeight: =true
    Width: =80
```

---

## 7. Screen Type Templates

### 7.1 Index / Dashboard Screen

**From Stitch**: Module dashboard with KPIs + recent records + activity

| Region | X | Y | Width | Height | Control |
|--------|---|--:|------:|-------:|---------|
| LeftNav | 0 | 0 | 194 | 756 | HtmlViewer/Gallery |
| TopBar | 200 | 6 | 1160 | 42 | HtmlViewer |
| TitleRow | 220 | 58 | 1126 | 60 | Title + NewBtn |
| KPIRow | 220 | 130 | 1126 | 96 | 4x AutoLayout cards |
| TabBar | 220 | 238 | 1126 | 40 | Horizontal button group |
| Gallery | 220 | 290 | 1126 | Fill | Vertical gallery, WrapCount=1 |
| ActivityPanel | 220 | Bottom | 1126 | Auto | Right-adjacent activity |

**Required YAML properties**:
```yaml
Screen.Properties:
  Fill: =RGBA(248,250,252,1)
  OnVisible: |-    # Theme + collections + refresh

LeftNav:           # HtmlViewer or Gallery nav
  Width: =194
  Height: =756

KPIRow:            # AutoLayout Horizontal, 4 children
  Width: =Parent.Width
  LayoutGap: =16

Gallery:           # Data list
  Variant: galleryVertical
  WrapCount: =1
  TemplateSize: =72
  Items: =Filter(MainDB_Dept, FormCode = gblReplicaFormCode)
```

### 7.2 New / Edit Screen

**From Stitch**: Left nav + main form + optional right panel

| Region | X | Y | Width | Height | Control |
|--------|---|--:|------:|-------:|---------|
| LeftNav | 0 | 0 | 224 | 756 | HtmlViewer |
| MainForm | 240 | 130 | 720 | 496 | Section cards |
| RightPanel | 1046 | 130 | 320 | 622 | Workflow + Attachments |
| ActionBar | 240 | 650 | 1106 | 80 | Cancel + Save + Submit |

**Form section card YAML**:
```yaml
con_HeaderSection:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Vertical
    LayoutGap: =12
    PaddingLeft: =20
    PaddingRight: =20
    PaddingTop: =16
    PaddingBottom: =16
    Width: =Parent.Width
    Fill: =RGBA(255,255,255,1)
    RadiusTopLeft: =8
    RadiusTopRight: =8
    RadiusBottomLeft: =8
    RadiusBottomRight: =8
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =1
    DropShadow: =DropShadow.None
    LayoutMinHeight: =0
    LayoutMinWidth: =0
  Children:
    - con_SectionHeader:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          LayoutDirection: =LayoutDirection.Horizontal
          LayoutGap: =8
          PaddingBottom: =12
          BorderColor: =gblTheme.BorderColor
          BorderThickness: =0
          Width: =Parent.Width
          LayoutMinHeight: =0
          LayoutMinWidth: =0
        Children:
          - icn_HeaderIcon:
              Control: Icon@2.0.0
              Properties:
                Icon: =Icon.Info
                Color: =gblTheme.PrimaryColor
                Size: =20
                Width: =24
                Height: =24
          - lbl_SectionTitle:
              Control: Label@2.5.1
              Properties:
                Text: ="Header Information"
                Size: =14
                FontWeight: =FontWeight.Semibold
                Color: =gblTheme.TextPrimary
                Width: =Parent.Width - 40
                LayoutMinHeight: =30
                LayoutMinWidth: =100
    - con_FieldsGrid:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          LayoutDirection: =LayoutDirection.Horizontal
          LayoutGap: =16
          Width: =Parent.Width
          LayoutMinHeight: =0
          LayoutMinWidth: =0
```
**Inside the fields grid**: Each field is `Width: =(Parent.Width - 16)/2` for 2-column, or `Width: =(Parent.Width - 32)/3` for 3-column.

### 7.3 Detail Screen

**From Stitch**: Read-only view with workflow timeline + activity

| Region | X | Y | Width | Height | Control |
|--------|---|--:|------:|-------:|---------|
| LeftNav | 0 | 0 | 224 | 756 | HtmlViewer |
| RecordHeader | 240 | 130 | 720 | 90 | Record summary + status |
| ReadOnlyFields | 240 | 236 | 720 | Auto | Section cards (read-only) |
| RightPanel | 1046 | 130 | 320 | 622 | Workflow + Attachments + Comments |
| ActionBar | 240 | 650 | 1106 | 80 | Edit + Back |

**Read-only field pattern**:
```yaml
lbl_FieldLabel:
  Control: Label@2.5.1
  Properties:
    Text: ="Transfer Date"
    Size: =10
    FontWeight: =FontWeight.Semibold
    Color: =gblTheme.TextSecondary
lbl_FieldValue:
  Control: Label@2.5.1
  Properties:
    Text: =ThisItem.TransferDate
    Size: =11
    Color: =gblTheme.TextPrimary
```

### 7.4 Approval Screen

**From Stitch**: Approval action hub with current step + action buttons

| Region | X | Y | Width | Height | Control |
|--------|---|--:|------:|-------:|---------|
| RecordSummary | 240 | 130 | 1126 | 90 | Key fields |
| WorkflowTimeline | 240 | 236 | 720 | 200 | Vertical stepper (HtmlViewer) |
| ApprovalActions | 240 | 452 | 720 | 200 | Approve/Reject/Return buttons |
| Comments | 240 | 668 | 720 | 80 | Comment input |
| RightPanel | 1046 | 130 | 320 | 622 | Attachments + history |

---

## 8. KPI Card Pattern

**From Stitch design**: 4 horizontal metric cards with icon, label, value, trend

```yaml
# One KPI card in the row
con_KPICard:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Horizontal
    LayoutGap: =12
    PaddingLeft: =16
    PaddingRight: =16
    PaddingTop: =16
    PaddingBottom: =16
    Width: =(Parent.Width - 48) / 4   # 4 cards, 3 gaps of 16px
    Fill: =RGBA(255,255,255,1)
    RadiusTopLeft: =8
    RadiusTopRight: =8
    RadiusBottomLeft: =8
    RadiusBottomRight: =8
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =1
    DropShadow: =DropShadow.Level1
    LayoutMinHeight: =80
    LayoutMinWidth: =0
    AlignInContainer: =AlignInContainer.Stretch
  Children:
    - icn_KPI:
        Control: Icon@2.0.0
        Properties:
          Icon: =ThisItem.Icon
          Color: =gblTheme.PrimaryColor
          Size: =24
          Width: =40
          Height: =40
    - con_KPITextContainer:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          LayoutDirection: =LayoutDirection.Vertical
          Width: =Parent.Width - 52
          LayoutMinHeight: =0
          LayoutMinWidth: =0
          FillPortions: =1
        Children:
          - lbl_KPIValue:
              Control: Label@2.5.1
              Properties:
                Text: =ThisItem.Value
                Size: =18
                FontWeight: =FontWeight.Bold
                Color: =gblTheme.TextPrimary
          - lbl_KPILabel:
              Control: Label@2.5.1
              Properties:
                Text: =ThisItem.Label
                Size: =10
                Color: =gblTheme.TextSecondary
```

---

## 9. Tab Bar Pattern

**From Stitch design**: Horizontal tab row for filtering

```yaml
con_TabBar:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Horizontal
    LayoutGap: =0
    Width: =Parent.Width
    LayoutMinHeight: =0
    LayoutMinWidth: =0
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =0
  Children:
    - btn_TabAll:
        Control: Button@0.0.45
        Properties:
          Text: ="All"
          Appearance: =ButtonType.Subtle
          Width: =80
          Height: =36
          OnSelect: =Set(varTab, "all")
          AccessibleLabel: ="All records tab"
    - btn_TabPending:
        Control: Button@0.0.45
        Properties:
          Text: ="Pending"
          Appearance: =If(varTab = "pending", ButtonType.Primary, ButtonType.Subtle)
          Width: =80
          Height: =36
          OnSelect: =Set(varTab, "pending")
          AccessibleLabel: ="Pending records tab"
```

---

## 10. Workflow Timeline Pattern (HtmlViewer)

**From Stitch right panel**: Vertical stepper with status dots

```yaml
htm_WorkflowTimeline:
  Control: HtmlViewer@2.1.0
  Properties:
    Width: =Parent.Width
    Height: =240
    AutoHeight: =false
    PaddingLeft: =0
    PaddingRight: =0
    PaddingTop: =0
    PaddingBottom: =0
    HtmlText: |=  // Generate from collection
      =Concat(
        colWorkflowSteps,
        $"
        <div style='display:flex;gap:8px;margin-bottom:12px;
                    opacity:{If(ThisItem.Status = ""Completed"", ""1"", ""0.4"")};'>
          <div style='width:20px;height:20px;border-radius:50%;
                      background:{If(ThisItem.Status = ""Completed"", ""#0078d4"", ""#e5e7eb"")};
                      display:flex;align-items:center;justify-content:center;'>
            <span style='font-size:10px;color:white;'>{If(ThisItem.Status = ""Completed"", "✓", ThisItem.StepNumber)}</span>
          </div>
          <div>
            <div style='font-size:12px;font-weight:600;color:#0f172a;'>{ThisItem.StepName}</div>
            <div style='font-size:10px;color:#64748b;'>{ThisItem.Timestamp}</div>
          </div>
        </div>"
      )
```

---

## 11. Naming Convention (Full)

Every control MUST follow: **`<ScreenCode>_<ControlTypePrefix>_<Purpose>`**

### 11.1 Control Type Prefix Reference

| Prefix | Control Types |
|--------|---------------|
| `con` | GroupContainer, Container |
| `lbl` | Label, ModernText |
| `btn` | Button, ModernButton |
| `txt` | TextInput, ModernTextInput |
| `drp` | Dropdown, ModernDropdown |
| `cmb` | ComboBox, ModernComboBox |
| `chk` | CheckBox, ModernCheckbox |
| `tgl` | Toggle, ModernToggle |
| `dtp` | DatePicker, ModernDatePicker |
| `rdo` | Radio, ModernRadioGroup |
| `gal` | Gallery, ModernGallery |
| `frm` | Form, EditForm |
| `htm` | HtmlText, HtmlViewer |
| `img` | Image |
| `icn` | Icon, ModernIcon |
| `shp` | Rectangle, Circle |
| `att` | Attachments |
| `lst` | ListBox |
| `tab` | TabList, ModernTabList |
| `sli` | Slider |
| `rat` | Rating |
| `cmp` | CanvasComponent |
| `tmr` | Timer |

### 11.2 ScreenCode Derivation

```
ScreenCode = FileName without .pa.yaml, strip leading numbers, abbreviate:

Management → Mgmt
Dashboard → Dash
Report → Rpt
Submission → Sub
Approval(s) → Appr
Document → Doc
Configuration → Cfg
Administration → Admin
Information → Info
Department → Dept
Index → Idx
Details → Det
```

**Example**: `015_IT_EAF_MgmtReportDashboard.pa.yaml` → ScreenCode `IT_EAF_MgmtRptDash`

---

## 12. Power Fx Formula Patterns (Stitch-Backed)

### 12.1 OnVisible Pattern

```yaml
OnVisible: |-
  =// Set theme
  Set(gblITTheme, { ... });
  // Set replica context
  Set(gblReplicaDepartment, "Store");
  Set(gblReplicaDepartmentCode, "STR");
  Set(gblReplicaSite, "Johor");
  Set(gblReplicaFormCode, "SWASTE");
  Set(gblReplicaFormTitle, "Scheduled Waste Transfer Note");
  Set(gblReplicaUserEmail, Lower(User().Email));
  Set(gblReplicaUserName, User().FullName);
  Set(gblReplicaSelectedRecord, Coalesce(gblReplicaSelectedRecord, {ID: Blank(), Title: "", Status: {Value: ""}, FormCode: ""}));
  // Refresh data
  Refresh(MainDB_STR);
  // Init state
  Set(varLoading, false);
  Set(gblReplicaScreenMode, "new");
```

### 12.2 Gallery Items Pattern (Stitch-Backed)

```yaml
# Filter by FormCode + tab + search
Items: |=Filter(
    MainDB_STR,
    FormCode = "SWASTE",
    varSearchText in Title || IsBlank(varSearchText),
    varTab = "all" || CurrentStatus.Value = varTab
  )
```

### 12.3 Navigate Pattern (Stitch Screen Transitions)

```yaml
# From Index → New
OnSelect: |=Set(gblReplicaSelectedRecord, Defaults(MainDB_STR));
  Navigate(scrSTR_SWASTE_New, ScreenTransition.Cover)

# From Index → Detail
OnSelect: |=Set(gblReplicaSelectedRecord, ThisItem);
  Navigate(scrSTR_SWASTE_Detail, ScreenTransition.Cover)

# Back to Index
OnSelect: =Navigate(scrSTR_SWASTE_Index, ScreenTransition.Fade)
```

### 12.4 Patch Submit Pattern

```yaml
OnSelect: |-
  =Set(varSubmitting, true);
  Patch(MainDB_STR,
    Defaults(MainDB_STR),
    {
      Title: STR_SWASTE_New_txt_Title.Text,
      FormCode: "SWASTE",
      CurrentStatus: {Value: "Draft"},
      DeptCode: "STR",
      SiteCode: "JHR",
      CreatedBy: gblReplicaUserName,
      CreatedByEmail: gblReplicaUserEmail,
      CreatedDate: Now()
    }
  );
  Set(varSubmitting, false);
  Notify("Record saved successfully.", NotificationType.Success, 3000);
  Navigate(scrSTR_SWASTE_List, ScreenTransition.Fade)
```

---

## 13. PA YAML Compliance Gates

Before any screen is considered complete, verify:

### 13.1 Structural Compliance
- [ ] `LayoutMinWidth` and `LayoutMinHeight` set on EVERY control
- [ ] No hardcoded `Width` that exceeds parent
- [ ] `AlignInContainer.Stretch` children have `LayoutMinWidth: =0`
- [ ] No floating/lost controls (all in proper Children arrays)
- [ ] `DropShadow` set explicitly on all containers
- [ ] `RadiusTopLeft` etc. set on all card containers (8px)
- [ ] No duplicate control names within file
- [ ] ScreenCode prefix on all control names

### 13.2 Formula Compliance
- [ ] All Power Fx formulas start with `=`
- [ ] No `:` or `#` in single-line formulas (use multiline `|-`)
- [ ] Comments use `//` not YAML `#`
- [ ] Choice fields use `.Value` suffix: `ThisItem.CurrentStatus.Value`
- [ ] SharePoint columns match actual internal names
- [ ] `User().Email` / `User().FullName` for people defaults
- [ ] `FormCode` filter on all gallery Items formulas

### 13.3 Typography Compliance
- [ ] Font sizes match the size table in Section 3
- [ ] Font weights match design (Semibold for labels, Normal for body)
- [ ] Colors reference theme object (`gblTheme.TextPrimary`) not hardcoded
- [ ] Status badges have color formulas per Section 6.11

### 13.4 Layout Compliance
- [ ] Header height matches design (42px top bar)
- [ ] Left nav width matches design (194-224px)
- [ ] Card spacing matches design (16-20px padding)
- [ ] Field gaps match design (12px vertical)
- [ ] Button heights match design (36-40px)
- [ ] KPI cards match design (~80-96px height)
- [ ] Right panel width matches design (300-320px)

### 13.5 Naming Compliance
- [ ] All controls use `<ScreenCode>_<Prefix>_<Purpose>` format
- [ ] No legacy names (no `lblTitle`, `conHeader`, `btnSave`)
- [ ] No duplicate control names across screens
- [ ] Components use `cmpXxx_` prefix

### 13.6 Data Source Compliance
- [ ] No premium connectors
- [ ] No Dataverse or SQL
- [ ] SharePoint lists use correct MainDB_Dept name
- [ ] `Office365Users` for people lookup
- [ ] `Office365Outlook` for email send
- [ ] Power Automate `.Run()` for approval workflows

---

## 14. Stitch CSS → Canvas YAML Property Mapping

| Stitch CSS | Canvas YAML Property(s) | Example |
|-----------|------------------------|---------|
| `width: 720px` | `Width: =720` | Fixed width |
| `height: 40px` | `Height: =40` | Fixed height |
| `display: flex` | `Variant: AutoLayout` | With LayoutDirection |
| `flex-direction: column` | `LayoutDirection: =LayoutDirection.Vertical` | Column layout |
| `gap: 16px` | `LayoutGap: =16` | Between children |
| `padding: 16px` | `PaddingLeft: =16` etc. | All 4 sides individually |
| `border-radius: 8px` | `RadiusTopLeft: =8` etc. | All 4 corners individually |
| `background: #fff` | `Fill: =RGBA(255,255,255,1)` | Convert hex to RGBA |
| `border: 1px solid #CBD5E1` | `BorderThickness: =1`, `BorderColor: =RGBA(203,213,225,1)` | Color + thickness |
| `box-shadow` | `DropShadow: =DropShadow.Level1` | Power Apps shadow level |
| `font-size: 24px` | `Size: =18` (classic) | See typography table |
| `font-weight: 600` | `FontWeight: =FontWeight.Semibold` | Semibold |
| `color: #0F172A` | `Color: =gblTheme.TextPrimary` | Use theme token |
| `display: none` | `Visible: =false` | Conditional visibility |
| `opacity: 0.4` | Combined with `Visible` or `Color` formula | Disabled/inactive style |

---

## 15. Screen Dimension Quick Reference Card

```
┌──────────────────────────────────────────────────────────────────┐
│ Screen: 1366 × 768                                               │
│                                                                  │
│  ┌──────────┐  ┌────────────────────────────────────────────┐    │
│  │          │  │  TopBar (X=200, Y=6, W=1146-1160, H=42)   │    │
│  │ LeftNav  │  │  ┌──────────────────────────────────────┐  │    │
│  │ (X=0,    │  │  │ TitleArea (H=60)                     │  │    │
│  │  Y=0,    │  │  └──────────────────────────────────────┘  │    │
│  │  W=194-  │  │  ┌──────────────────────────────────────┐  │    │
│  │  224,    │  │  │ KPI Cards Row (H=96)                 │  │    │
│  │  H=756)  │  │  └──────────────────────────────────────┘  │    │
│  │          │  │  ┌──────────────────────────────────────┐  │    │
│  │          │  │  │ Tab Bar (H=40)                       │  │    │
│  │          │  │  └──────────────────────────────────────┘  │    │
│  │          │  │  ┌───────────────────────────────────┐ ┌──┐│    │
│  │          │  │  │ Main Content Area                  │ │R ││    │
│  │          │  │  │ (Card sections, form fields,       │ │i ││    │
│  │          │  │  │  gallery, read-only data)          │ │g ││    │
│  │          │  │  │                                    │ │h ││    │
│  │          │  │  │                                    │ │t ││    │
│  │          │  │  │                                    │ │  ││    │
│  │          │  │  │                                    │ │P ││    │
│  │          │  │  │                                    │ │a ││    │
│  │          │  │  │                                    │ │n ││    │
│  │          │  │  │                                    │ │e ││    │
│  │          │  │  └───────────────────────────────────┘ │l ││    │
│  │          │  │  ┌────────────────────────────────────┐ │  ││    │
│  │          │  │  │ Action Bar (H=80)                  │ └──┘│    │
│  │          │  │  └────────────────────────────────────┘      │    │
│  └──────────┘  └────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 16. Key Properties Checklist for Each Screen

| # | Check | Detail |
|---|-------|--------|
| 1 | Screen `Fill` | `RGBA(248,250,252,1)` — light screen bg |
| 2 | Screen `OnVisible` | Theme + replica context + refresh |
| 3 | Left nav width | 194-224px fixed |
| 4 | Top bar position | X=200, Y=6, Width fills |
| 5 | Title height | 60px |
| 6 | All cards | 8px radius, 1px border, white fill |
| 7 | All labels | Correct Size from typography table |
| 8 | All inputs | Height=40, proper labels |
| 9 | Buttons | Height=36-40, correct Appearance |
| 10 | `LayoutMinWidth` | `=0` on stretched children |
| 11 | `LayoutMinHeight` | `=0` on all autolayout children |
| 12 | `DropShadow` | Set on ALL containers |
| 13 | Control names | Follow naming convention |
| 14 | Gallery `Items` | Filter by FormCode |
| 15 | Choice fields | `.Value` suffix |
| 16 | Status badges | Color formula per status |
| 17 | No hardcoded colors | Use theme object |
| 18 | No `:` in single-line | Multiline `|-` for complex |
| 19 | Navigation transitions | `ScreenTransition.Fade` for back |
| 20 | Right panel width | 300-320px if present |

---

> **How to use this spec**: For each new screen from a Stitch design, apply the layout dimensions from Section 2.2, map Stitch font sizes using Section 3.2, apply the color palette from Section 4, use the container pattern from Section 5, and verify against the compliance gates in Section 13. Every Stitch HTML element has a direct Canvas YAML equivalent in this reference.

---

## 17. Modern vs Classic Control Decision Guide

### 17.1 Decision Matrix

| Factor | Choose Classic | Choose Modern (Fluent) |
|--------|:--------------:|:----------------------:|
| Custom colors/borders per control | ✅ Full RGBA per property | ⚠️ Theme-driven, limited |
| Compact/tight layouts | ✅ Yes, tight 28-36px heights | ❌ Larger min heights (~40px) |
| Stitch pixel-perfect replication | ✅ Best choice | ❌ Fluent spacing differs |
| Microsoft Fluent 2 look | ❌ Manual effort | ✅ Built-in |
| Micro-interactions (hover, pressed) | ✅ Per-property (`HoverFill`, `PressedColor`) | ⚠️ Limited to Fluent tokens |
| Accessibility (ARIA, focus) | ⚠️ Manual via `AccessibleLabel` | ✅ Built-in |
| Feb 2026 Property Renames | ✅ Unaffected | ⚠️ Must use new names (`Color` not `FontColor`) |
| Screen reader output | ⚠️ Requires `AccessibleLabel` | ✅ Built-in ARIA roles |
| Multi-line text display | ✅ `AutoHeight` + `Wrap` | ✅ `Wrap` property |
| Form inputs validation | ✅ Flexible | ✅ `ValidationState` enum |
| Inline SVG / HtmlViewer inside | ✅ Works | ✅ Works |

### 17.2 IOI Recommendation

| Screen Region | Recommended Control Family | Reason |
|--------------|:--------------------------:|--------|
| Page titles, labels | **Classic** (`Label@2.5.1`) | Full font/color control, compact sizing |
| Form input fields | **Modern** (`ModernTextInput`) | `ValidationState`, `Placeholder`, `TriggerOutput` |
| Dropdowns / ComboBox | **Modern** (`ModernDropdown`, `ModernComboBox`) | Better search, `ValidationState` |
| Buttons (primary/secondary) | **Modern** (`Button@0.0.45`) | `ButtonType` enum, built-in Fluent styling |
| Status badges | **Classic** (`Label@2.5.1`) | Full RGBA control for status colors |
| KPI cards | **Classic** (`Label`) + **Classic** (`Icon`) | Exact font size + icon control |
| Gallery rows | **Classic** (`Gallery@2.15.0`) | `WrapCount`, `TemplateSize`, `DelayItemLoading` |
| Rich read-only areas | **Classic** (`HtmlViewer@2.1.0`) | Full HTML/CSS control |
| Icons | **Classic** (`Icon@2.0.0`) | Simple `Icon.Name` syntax |
| Tables / grids | **Classic** (`Gallery` with `WrapCount`) | Only option for tabular data |

### 17.3 Version Pinning Best Practice

```yaml
# CORRECT — pin major.minor version for reproducibility
lbl_Title:
  Control: Label@2.5.1          # Pinned to 2.5.x
btn_Submit:
  Control: ModernButton@2.0.0   # Pinned to 2.0.x
txt_Name:
  Control: ModernTextInput@1.1.0 # Pinned to 1.1.x

# WRONG — no version, may auto-upgrade and break layout
lbl_Title:
  Control: Label                 # May upgrade to incompatible version
```

---

## 18. Responsive & Tablet Variant Patterns

### 18.1 Canvas Size Adaptation

| Screen Width | Layout Strategy | Changes |
|:------------:|----------------|---------|
| 1366-1920px | Full desktop | All panels visible, 2-column forms |
| 1024-1365px | Compact desktop | Sidebar collapsible, slightly narrower gaps |
| 768-1023px | Tablet landscape | Sidebar hidden (hamburger), 2-column → 1-column |
| 360-767px | Mobile portrait | Full-stack vertical, bottom action bar |

### 18.2 Responsive Sidebar Pattern

```yaml
# Sidebar container with responsive visibility
con_Sidebar:
  Control: GroupContainer@1.5.0
  Variant: ManualLayout
  Properties:
    Width: =If(App.Width < 1024, 0, 224)
    Visible: =If(App.Width < 1024, varSidebarOpen, true)
    X: =0
    Y: =0
    Height: =App.Height
    Fill: =RGBA(255,255,255,1)
    LayoutMinHeight: =0
    LayoutMinWidth: =0
```

### 18.3 Responsive Field Grid Pattern

```yaml
con_FieldsGrid:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Horizontal
    LayoutGap: =16
    Width: =Parent.Width
    LayoutMinHeight: =0
    LayoutMinWidth: =0
  Children:
    - con_FieldCol1:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          Width: =If(App.Width < 768, Parent.Width, (Parent.Width - 16) / 2)
          LayoutMinHeight: =0
          LayoutMinWidth: =0
    - con_FieldCol2:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          Width: =If(App.Width < 768, Parent.Width, (Parent.Width - 16) / 2)
          LayoutMinHeight: =0
          LayoutMinWidth: =0
          Visible: =If(App.Width < 768, false, true)
```

### 18.4 Responsive KPI Row Pattern

```yaml
# KPI row — 4 cards on desktop, 2x2 on tablet
con_KPIRow:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Horizontal
    LayoutGap: =16
    Wrap: =If(App.Width < 768, true, false)
    Width: =Parent.Width
```

### 18.5 Responsive Right Panel Pattern

```yaml
# Right panel moves below main content on narrow screens
con_RightPanel:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    Width: =If(App.Width < 1024, Parent.Width, 320)
    FillPortions: =0
    LayoutDirection: =LayoutDirection.Vertical
    LayoutMinHeight: =0
    LayoutMinWidth: =0
    Visible: =If(App.Width < 1024, varShowPanel, true)
```

---

## 19. Error / Empty / Loading State Patterns

### 19.1 Loading Spinner Pattern

```yaml
pro_LoadingSpinner:
  Control: ModernSpinner@1.0.0
  Properties:
    Visible: =varLoading
    Size: =SpinnerSize.Large
    Label: ="Loading..."
    Width: =200
    Height: =200
    X: =(Parent.Width - 200) / 2
    Y: =(Parent.Height - 200) / 2
```

### 19.2 Loading Overlay Pattern

```yaml
con_LoadingOverlay:
  Control: GroupContainer@1.5.0
  Variant: ManualLayout
  Properties:
    Visible: =varLoading
    Width: =Parent.Width
    Height: =Parent.Height
    Fill: =RGBA(255,255,255,0.7)
    X: =0
    Y: =0
```

### 19.3 Empty State Pattern

```yaml
con_EmptyState:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    Visible: =CountRows(gal_Records.AllItems) = 0 && !varLoading
    LayoutDirection: =LayoutDirection.Vertical
    LayoutGap: =8
    Width: =Parent.Width
    PaddingTop: =40
    PaddingBottom: =40
    AlignInContainer: =AlignInContainer.Center
  Children:
    - icn_EmptyIcon:
        Control: Icon@2.0.0
        Properties:
          Icon: =Icon.Empty
          Color: =gblTheme.TextMuted
          Size: =48
          Width: =60
          Height: =60
    - lbl_EmptyTitle:
        Control: Label@2.5.1
        Properties:
          Text: ="No records found"
          Size: =14
          FontWeight: =FontWeight.Semibold
          Color: =gblTheme.TextPrimary
          Align: =Align.Center
    - lbl_EmptyDesc:
        Control: Label@2.5.1
        Properties:
          Text: ="Create a new record or adjust your filters."
          Size: =11
          Color: =gblTheme.TextSecondary
          Align: =Align.Center
```

### 19.4 Error State Pattern

```yaml
lbl_ErrorBanner:
  Control: Label@2.5.1
  Properties:
    Visible: =varHasError
    Text: =varErrorMessage
    Size: =11
    FontWeight: =FontWeight.Semibold
    Color: =RGBA(255,255,255,1)
    Fill: =gblTheme.DangerColor
    Width: =Parent.Width
    PaddingLeft: =16
    PaddingRight: =16
    PaddingTop: =8
    PaddingBottom: =8
    RadiusTopLeft: =4
    RadiusTopRight: =4
    RadiusBottomLeft: =4
    RadiusBottomRight: =4
```

### 19.5 State Variable Pattern

```yaml
# In OnVisible:
OnVisible: |-
  =Set(varLoading, true);
  Set(varHasError, false);
  Set(varErrorMessage, "");
  // ... fetch data ...
  Set(varLoading, false)

# In Patch/Power Automate calls (error handling):
OnSelect: |-
  =Set(varSubmitting, true);
  Set(varHasError, false);
  // Use IfError (Power Fx 2024+) or ForAll/Notify
  Patch(MainDB_Dept, ...);
  If(IsEmpty(Errors(MainDB_Dept)),
    Notify("Saved.", Success, 3000),
    Set(varHasError, true);
    Set(varErrorMessage, First(Errors(MainDB_Dept)).Message)
  );
  Set(varSubmitting, false)
```

---

## 20. Form Field Validation Patterns

### 20.1 Required Field Validation

```yaml
# ModernTextInput — validation state
txt_Title:
  Control: ModernTextInput@1.1.0
  Properties:
    Default: =""
    Required: =true
    ValidationState: =If(
      IsBlank(txt_Title.Text) && varSubmitting,
      ValidationState.Error,
      ValidationState.None
    )
    AccessibleLabel: ="Title (required)"

# Helper text shown on validation failure
lbl_TitleError:
  Control: Label@2.5.1
  Properties:
    Visible: =IsBlank(txt_Title.Text) && varSubmitting
    Text: ="Title is required"
    Size: =9
    Color: =gblTheme.DangerColor
    PaddingLeft: =4
```

### 20.2 Validation Per Field Type

| Field Type | Validation Rule | Error Message |
|-----------|----------------|---------------|
| Text (required) | `IsBlank(txt_Field.Text)` | `"[Label] is required"` |
| Email | `!IsMatch(txt_Email.Text, Match.Email)` | `"Invalid email format"` |
| Number (range) | `txt_Number.Value < 0 \|\| txt_Number.Value > 999999` | `"Value out of range (0-999,999)"` |
| Date (future) | `dtp_Date.SelectedDate <= Today()` | `"Date must be in the future"` |
| Dropdown | `IsBlank(drp_Field.Selected.Value)` | `"Please select a [Label]"` |
| Multi-select | `CountRows(cmb_Field.SelectedItems) = 0` | `"Select at least one [Label]"` |
| File upload | `CountRows(att_Field.Attachments) = 0` | `"Please attach a file"` |
| Text (min length) | `Len(txt_Field.Text) < 5` | `"[Label] must be at least 5 characters"` |

### 20.3 Submit-Triggered Validation Pattern

```yaml
# On Submit button — validate all fields, block submission if any fail
OnSelect: |-
  =// Validate all required fields
  Set(varSubmitting, true);
  If(
    IsBlank(txt_Title.Text)
      || IsBlank(drp_Category.Selected.Value)
      || IsBlank(txt_Site.Text),
    // Validation failed — show errors, block submit
    Set(varSubmitting, false);
    Notify("Please fill all required fields.", NotificationType.Warning, 3000),
    // Validation passed — proceed
    Set(varSubmitting, true);
    Patch(...);
    Set(varSubmitting, false);
    Navigate(scr_List, Fade)
  )
```

---

## 21. People & Office365Users Integration Patterns

### 21.1 People Picker Gallery

```yaml
gal_PeoplePicker:
  Control: Gallery@2.15.0
  Variant: galleryVertical
  Properties:
    Items: =Office365Users.SearchUser({searchTerm: txt_SearchPerson.Text, top: 10})
    TemplateSize: =56
    TemplatePadding: =0
    Width: =Parent.Width
    Height: =280
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =1
    ShowScrollbar: =true
  Children:
    - con_PersonRow:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          LayoutDirection: =LayoutDirection.Horizontal
          LayoutGap: =12
          PaddingLeft: =12
          PaddingRight: =12
          PaddingTop: =8
          PaddingBottom: =8
          Width: =Parent.Width
        Children:
          - lbl_AvatarLetter:
              Control: Label@2.5.1
              Properties:
                Text: =Left(ThisItem.DisplayName, 1)
                Size: =12
                FontWeight: =FontWeight.Bold
                Color: =RGBA(255,255,255,1)
                Fill: =gblTheme.PrimaryColor
                Width: =36
                Height: =36
                RadiusTopLeft: =18
                RadiusTopRight: =18
                RadiusBottomLeft: =18
                RadiusBottomRight: =18
                Align: =Align.Center
                VerticalAlign: =VerticalAlign.Middle
          - con_PersonDetails:
              Control: GroupContainer@1.5.0
              Variant: AutoLayout
              Properties:
                LayoutDirection: =LayoutDirection.Vertical
                Width: =Parent.Width - 60
                LayoutGap: =2
              Children:
                - lbl_PersonName:
                    Control: Label@2.5.1
                    Properties:
                      Text: =ThisItem.DisplayName
                      Size: =12
                      FontWeight: =FontWeight.Semibold
                - lbl_PersonEmail:
                    Control: Label@2.5.1
                    Properties:
                      Text: =ThisItem.Mail
                      Size: =10
                      Color: =gblTheme.TextSecondary
```

### 21.2 Person Display (Read-Only) with Default to Current User

```yaml
# Default requester to current user
lbl_RequesterLabel:
  Control: Label@2.5.1
  Properties:
    Text: ="Requested By"
    Size: =10
    FontWeight: =FontWeight.Semibold
    Color: =gblTheme.TextSecondary
lbl_RequesterValue:
  Control: Label@2.5.1
  Properties:
    Text: =Coalesce(
      gblReplicaSelectedRecord.RequestedBy,
      User().FullName
    )
    Size: =11
    Color: =gblTheme.TextPrimary

# Person avatar circle with initials
lbl_PersonAvatar:
  Control: Label@2.5.1
  Properties:
    Text: |=Left(
      Coalesce(gblReplicaSelectedRecord.RequestedBy, User().FullName),
      1
    )
    Size: =12
    FontWeight: =FontWeight.Bold
    Color: =RGBA(255,255,255,1)
    Fill: =gblTheme.PrimaryColor
    Width: =32
    Height: =32
    RadiusTopLeft: =16
    RadiusTopRight: =16
    RadiusBottomLeft: =16
    RadiusBottomRight: =16
    Align: =Align.Center
    VerticalAlign: =VerticalAlign.Middle
```

### 21.3 People Search Combo Box (Modern)

```yaml
cmb_AssignTo:
  Control: ModernComboBox@2.0.0
  Properties:
    Items: =Office365Users.SearchUser({searchTerm: Self.SearchText, top: 20})
    Default: =gblReplicaSelectedRecord.AssignedTo
    ItemDisplayText: =ThisItem.DisplayName
    ItemSubText: =ThisItem.JobTitle
    SelectMultiple: =false
    IsSearchable: =true
    AccessibleLabel: ="Assign to"
```

### 21.4 Approver Identity Check Pattern

```yaml
# Show approve/reject only if current user is the approver
btn_Approve:
  Control: ModernButton@2.0.0
  Properties:
    Text: ="Approve"
    Appearance: =ButtonType.Primary
    Visible: =Lower(gblReplicaUserEmail) = Lower(ThisItem.ApproverEmail)
```

---

## 22. Animation & Transition Reference

### 22.1 Stitch Effect → Canvas Equivalent

| Stitch CSS Effect | Canvas YAML Equivalent | Limitation |
|------------------|------------------------|------------|
| `hover:bg-surface-low` | `HoverFill: =gblTheme.SurfaceContainerLow` | ✅ Works on containers + buttons |
| `hover:text-primary` | `HoverColor: =gblTheme.PrimaryColor` | ✅ Works on buttons |
| `transition-colors` | Not animatable | ❌ Instant switch, no smooth fade |
| `active:scale-95` | `PressedFill: =gblTheme.PrimaryContainer` | ✅ Scale not supported, color works |
| `focus:ring` | `FocusedBorderColor` + `FocusedBorderThickness` | ✅ Focus ring available |
| `opacity: 0.4` | Set `Color` with alpha or use `DisplayMode.Disabled` | ✅ Works |
| Card hover elevation | `HoverFill` or border color change | ⚠️ No dynamic shadow change |
| Spinner (loading) | `ModernSpinner` with `Visible: =varLoading` | ✅ Built-in |
| Page slide transition | `ScreenTransition.Cover` / `.Fade` | ✅ Available on `Navigate()` |
| Scroll animation | Not available | ❌ Canvas apps don't support scroll-triggered animation |

### 22.2 Button Interaction States Reference

```yaml
# Classic Button — full interaction control
btn_Submit:
  Control: Classic/Button@2.2.0
  Properties:
    Text: ="Submit"
    Fill: =gblTheme.PrimaryColor                   # Normal state
    Color: =RGBA(255,255,255,1)                    # Normal text
    HoverFill: =RGBA(10,60,100,1)                  # Darker on hover
    HoverColor: =RGBA(255,255,255,1)               # White text on hover
    PressedFill: =RGBA(5,30,50,1)                  # Darkest when clicked
    PressedColor: =RGBA(255,255,255,1)             # White text pressed
    DisabledFill: =RGBA(226,232,240,1)             # Grey when disabled
    DisabledColor: =RGBA(148,163,184,1)            # Muted text disabled
    FocusedBorderColor: =gblTheme.AccentColor      # Focus outline
    FocusedBorderThickness: =2                     # Focus outline width
    DisplayMode: =If(varSubmitting, Disabled, Edit)

# Modern Button — Fluent-driven
btn_SubmitModern:
  Control: ModernButton@2.0.0
  Properties:
    Text: ="Submit"
    Appearance: =ButtonType.Primary                # Fluent manages hover/pressed
    Icon: =Icon.Send
    DisplayMode: =If(varSubmitting, DisplayMode.Disabled, DisplayMode.Edit)
```

### 22.3 Loading State on Buttons

```yaml
# Show spinner on button during submit
btn_Submit:
  Control: ModernButton@2.0.0
  Properties:
    Text: =If(varSubmitting, "Submitting...", "Submit")
    DisplayMode: =If(varSubmitting, DisplayMode.Disabled, DisplayMode.Edit)
# Spinner overlay on the button area
pro_SubmitSpinner:
  Control: ModernSpinner@1.0.0
  Properties:
    Visible: =varSubmitting
    X: =btn_Submit.X + btn_Submit.Width + 8
    Y: =btn_Submit.Y + 4
    Size: =SpinnerSize.Small
```

---

## 23. Extended Screen-Specific Templates

### 23.1 My Tasks / Approval Queue Screen

**From Stitch**: Task list with status badges + action buttons inline

| Region | X | Y | Width | Height |
|--------|---|--:|------:|-------:|
| LeftNav | 0 | 0 | 224 | 756 |
| PageTitle | 240 | 58 | 1126 | 60 |
| KPIRow | 240 | 130 | 1126 | 80 |
| TabBar | 240 | 222 | 1126 | 40 |
| TaskGallery | 240 | 274 | 1126 | Fill |
| RightPanel | — | — | — | Hidden (not needed) |

**Gallery template for each task item (TemplateSize: =80)**:
```yaml
- con_TaskRow:
    Control: GroupContainer@1.5.0
    Variant: AutoLayout
    Properties:
      LayoutDirection: =LayoutDirection.Horizontal
      LayoutGap: =16
      PaddingLeft: =16
      PaddingRight: =16
      PaddingTop: =12
      PaddingBottom: =12
      Width: =Parent.Width
    Children:
      - con_TaskInfo:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            LayoutDirection: =LayoutDirection.Vertical
            Width: =(Parent.Width - 240)
            FillPortions: =1
          Children:
            - lbl_TaskTitle:
                Control: Label@2.5.1
                Text: =ThisItem.Title
                Size: =12
                FontWeight: =FontWeight.Semibold
            - lbl_TaskMeta:
                Control: Label@2.5.1
                Text: =ThisItem.DeptCode & " · " & ThisItem.FormCode & " · Due: " & Text(ThisItem.DueDate)
                Size: =10
                Color: =gblTheme.TextSecondary
      - con_TaskStatus:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            LayoutDirection: =LayoutDirection.Vertical
            Width: =80
            AlignInContainer: =AlignInContainer.Center
          Children:
            - lbl_TaskBadge:  # Status badge per Section 6.11
                Control: Label@2.5.1
                Text: =ThisItem.CurrentStatus.Value
                Size: =9
                FontWeight: =FontWeight.Bold
                Color: =Switch(ThisItem.CurrentStatus.Value, ...)
                Fill: =Switch(ThisItem.CurrentStatus.Value, ...)
                RadiusTopLeft: =12
                RadiusTopRight: =12
                RadiusBottomLeft: =12
                RadiusBottomRight: =12
                PaddingLeft: =10
                PaddingRight: =10
                PaddingTop: =4
                PaddingBottom: =4
      - con_TaskActions:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            LayoutDirection: =LayoutDirection.Horizontal
            LayoutGap: =8
            Width: =140
            AlignInContainer: =AlignInContainer.Center
          Children:
            - btn_Review:
                Control: ModernButton@2.0.0
                Text: ="Review"
                Appearance: =ButtonType.Primary
                Width: =70
                Height: =32
                OnSelect: |=Set(gblReplicaSelectedRecord, ThisItem);
                  Navigate(scr_Detail, ScreenTransition.Cover)
            - btn_Approve:
                Control: ModernButton@2.0.0
                Text: =Icon.Checkmark
                Appearance: =ButtonType.Subtle
                Width: =40
                Height: =32
                Visible: =Lower(gblReplicaUserEmail) = Lower(ThisItem.ApproverEmail)
```

### 23.2 Action Hub / Workflow Decision Screen

**From Stitch**: Single-record review with Approve/Reject/Return buttons

```yaml
# Workflow action bar
con_ActionHub:
  Control: GroupContainer@1.5.0
  Variant: AutoLayout
  Properties:
    LayoutDirection: =LayoutDirection.Horizontal
    LayoutGap: =12
    PaddingLeft: =20
    PaddingRight: =20
    PaddingTop: =16
    PaddingBottom: =16
    Width: =Parent.Width
    Fill: =RGBA(255,255,255,1)
    RadiusTopLeft: =8
    RadiusTopRight: =8
    RadiusBottomLeft: =8
    RadiusBottomRight: =8
    BorderColor: =gblTheme.BorderColor
    BorderThickness: =1
  Children:
    - btn_ApproveAction:
        Control: ModernButton@2.0.0
        Text: ="Approve"
        Appearance: =ButtonType.Primary
        Width: =120
        Height: =40
        OnSelect: |=Set(varAction, "Approved");
          Set(gblReplicaSelectedRecord.CurrentStatus, {Value: "Approved"});
          Navigate(scr_Confirm, Fade)
    - btn_RejectAction:
        Control: ModernButton@2.0.0
        Text: ="Reject"
        Appearance: =ButtonType.Standard
        Width: =120
        Height: =40
        Fill: =gblTheme.DangerColor
        OnSelect: |=Set(varAction, "Rejected");
          Navigate(scr_RejectReason, Fade)
    - btn_ReturnAction:
        Control: ModernButton@2.0.0
        Text: ="Return for Revision"
        Appearance: =ButtonType.Subtle
        Width: =160
        Height: =40
        OnSelect: |=Set(varAction, "Returned");
          Navigate(scr_ReturnReason, Fade)
```

### 23.3 Dashboard with Charts

**From Stitch**: KPI row + chart + recent activity

```yaml
cht_StatusChart:
  Control: PieChart@2.0.0
  Properties:
    Items: =colChartData
    NumberOfSeries: =1
    Series: ="Count"
    XAngle: =0
    ShowLabels: =true
    Colors: =[gblTheme.SuccessColor, gblTheme.WarningColor, gblTheme.DangerColor, gblTheme.AccentColor]
    Width: =Parent.Width
    Height: =260

cht_Trend:
  Control: ColumnChart@2.0.0
  Properties:
    Items: =colMonthlyTrend
    NumberOfSeries: =1
    Series: ="Count"
    XAngle: =45
    Width: =Parent.Width
    Height: =260
```

---

## 24. Attachment Patterns

### 24.1 SharePoint Attachment Upload

```yaml
att_FileUpload:
  Control: Attachments@1.0.0
  Properties:
    Items: =gblReplicaSelectedRecord.Attachments
    MaxAttachments: =5
    AllowedFileTypes: =["image/*", "application/pdf", ".docx", ".xlsx"]
    MaxTotalSize: =10 * 1024 * 1024
    OnAddFile: |=Patch(AttachmentIndex_STR,
      Defaults(AttachmentIndex_STR),
      {
        ParentRecordID: gblReplicaSelectedRecord.ID,
        FileName: Self.FileName,
        FileSize: Self.FileSize
      }
    )
    Height: =120
    Width: =Parent.Width
```

### 24.2 Attachment Viewer (Read-Only)

```yaml
gal_AttachmentViewer:
  Control: Gallery@2.15.0
  Variant: galleryHorizontal
  Properties:
    Items: =gblReplicaSelectedRecord.Attachments
    TemplateSize: =80
    TemplatePadding: =8
    Width: =Parent.Width
    Height: =100
    ShowScrollbar: =true
  Children:
    - con_AttachmentCard:
        Control: GroupContainer@1.5.0
        Variant: AutoLayout
        Properties:
          LayoutDirection: =LayoutDirection.Vertical
          Width: =72
          Height: =80
          Fill: =RGBA(248,250,252,1)
          BorderColor: =gblTheme.BorderColor
          BorderThickness: =1
          RadiusTopLeft: =4
          RadiusTopRight: =4
          RadiusBottomLeft: =4
          RadiusBottomRight: =4
          PaddingTop: =8
        Children:
          - icn_File:
              Control: Icon@2.0.0
              Properties:
                Icon: =Icon.Attach
                Size: =24
                Color: =gblTheme.TextSecondary
          - lbl_FileName:
              Control: Label@2.5.1
              Properties:
                Text: :=ThisItem.Name
                Size: =8
                Align: =Align.Center
```

### 24.3 Drag-and-Drop Stitch-Style Upload Zone (HtmlViewer)

```yaml
htm_UploadZone:
  Control: HtmlViewer@2.1.0
  Properties:
    Width: =Parent.Width
    Height: =120
    AutoHeight: =false
    PaddingLeft: =0
    PaddingRight: =0
    PaddingTop: =0
    PaddingBottom: =0
    HtmlText: |-
      ="<div style='border:2px dashed #cbd5e1;border-radius:8px;padding:24px;text-align:center;cursor:pointer;'>
          <div style='font-size:28px;color:#94a3b8;'>📄</div>
          <div style='font-size:12px;color:#64748b;margin-top:8px;'>
            Drop files here or <b style='color:#0078d4;'>browse</b>
          </div>
          <div style='font-size:10px;color:#94a3b8;margin-top:4px;'>
            PDF, DOCX, XLSX, Images (max 10MB)
          </div>
        </div>"
```

---

## 25. HtmlViewer Best Practices & Anti-Patterns

### 25.1 When to Use HtmlViewer

| ✅ USE HtmlViewer | ❌ DON'T Use HtmlViewer |
|------------------|------------------------|
| Workflow stepper timeline | Data entry / form inputs |
| Activity / audit log with formatted rows | Clickable workflow actions |
| Rich read-only cards with mixed typography | Dynamic business logic |
| Status indicator with dot + label + date | Navigation links |
| Summary / KPI visual row (non-interactive) | Anything requiring user input |
| Attachment drop-zone visual (read-only preview) | Performance-critical galleries |
| Section header with icon + title + subtitle | Submit/save actions |

### 25.2 HtmlViewer Property Setup Rules

```yaml
# CORRECT — all padding set to 0, explicit height
htm_Example:
  Control: HtmlViewer@2.1.0
  Properties:
    Width: =Parent.Width
    Height: =240           # Fixed explicit height
    AutoHeight: =false     # Never use AutoHeight for layout
    PaddingLeft: =0        # Remove default padding — critical
    PaddingRight: =0
    PaddingTop: =0
    PaddingBottom: =0
    HtmlText: |=           # Multiline block scalar for complex HTML
      ="<div>...</div>"

# WRONG — default padding will misalign
htm_ExampleBad:
  Control: HtmlViewer@2.1.0
  Properties:
    HtmlText: ="<div>...</div>"
    # Missing: PaddingLeft/Right/Top/Bottom = 0
    # Missing: AutoHeight = false
```

### 25.3 HTML Inline CSS Rules for Canvas

| Stitch CSS | Canvas HtmlViewer CSS | Note |
|-----------|----------------------|------|
| `font-family: Inter` | `font-family: 'Segoe UI'` | Segoe UI is available in Power Apps |
| Tailwind classes | Inline styles only | No Tailwind in HtmlViewer |
| `gap: 8px` | `display:flex; gap:8px` | Flexbox works in HtmlViewer |
| `w-64` (256px) | `width: 256px` | Use explicit px values |
| `text-sm` (14px) | `font-size: 13px` | Explicit font-size |
| `rounded-lg` (8px) | `border-radius: 8px` | Explicit radius |
| `shadow-sm` | `box-shadow: 0 1px 2px rgba(0,0,0,0.05)` | Inline shadow |
| `bg-surface-low` | `background: #f1f5f9` | Always RGB/hex |

### 25.4 Performance Rules for HtmlViewer

- **Never** put HtmlViewer inside a Gallery template — each instance renders a full HTML document
- Use `Concat()` to generate HTML from collections instead of nested HtmlViewer
- Limit HtmlText length to ~2000 characters
- Use `&` string concatenation, not `$` string interpolation for dynamic values inside HtmlText
- Prefer `Set(colHTML, Concat(...))` + static binding over direct `Concat()` in HtmlText

---

## 26. PAC CLI Validation & Pack Commands

### 26.1 Workflow: .pa.yaml → Validated → .msapp

```
.pa.yaml screen files
    │
    ▼
pac canvas validate    ────  Fix PA1001/PA2106/PA2108 errors
    │
    ▼
pac canvas pack        ────  Produces .msapp
    │
    ▼
msapp_builder.py validate  ──  Verify .msapp structure
    │
    ▼
Power Apps Studio      ────  Open .msapp → File → Open → Browse
```

### 26.2 Validation Commands

```bash
# Validate a single screen file
pac canvas validate --pa-file scrDept_Form_New.pa.yaml

# Validate all screens in directory
pac canvas validate --sources ./Src

# Validate with strict mode
pac canvas validate --sources ./Src --strict
```

### 26.3 Pack Commands

```bash
# Pack sources into a new .msapp
pac canvas pack --sources ./Src --msapp ./output/DeptApp.msapp

# Pack with app name
pac canvas pack --sources ./Src --msapp ./output/DeptApp.msapp --app-name "Dept Forms"

# Pack and overwrite existing
pac canvas pack --sources ./Src --msapp ./output/DeptApp.msapp --overwrite
```

### 26.4 Unpack Commands

```bash
# Unpack existing .msapp for editing
pac canvas unpack --msapp ./DeptApp.msapp --sources ./Src

# Unpack to specific directory
pac canvas unpack --msapp ./DeptApp.msapp --sources ./canvas-sources
```

### 26.5 Common PAC Errors & Fixes

| Error Code | Meaning | Fix |
|-----------|---------|-----|
| PA1001 | Invalid YAML | Check for `:` or `#` in single-line formulas. Use multiline `\|-` |
| PA1002 | Invalid control type | Verify `Control:` value matches schema |
| PA2106 | Invalid property name | Check property spelling, Feb 2026 renames |
| PA2108 | Invalid property value | Wrong enum value or formula type |
| PA2110 | Missing required property | Add missing property to control |
| FormatException | Corrupt .msapp structure | Re-pack from clean sources |
| DuplicateName | Duplicate control names | Ensure unique `<ScreenCode>_<Prefix>_<Purpose>` names |

### 26.6 Python MSAPP Builder Validation

```bash
# Validate .msapp internal structure
python scripts/msapp-builder/msapp_builder.py validate --msapp ./output/DeptApp.msapp

# Quick check: .msapp is a valid ZIP with required files
python scripts/msapp-builder/msapp_builder.py check ./output/DeptApp.msapp
```

### 26.7 Bulk Validation Script Pattern

```powershell
# Validate all .pa.yaml files in a directory
Get-ChildItem -Path "./Src" -Filter "*.pa.yaml" -Recurse | ForEach-Object {
    Write-Host "Validating: $($_.Name)"
    pac canvas validate --pa-file $_.FullName 2>&1 | ForEach-Object { Write-Host $_ }
}
```
