---
name: msapp-builder
description: >
  Build Power Apps .msapp files programmatically from .pa.yaml sources.
  Covers ZIP structure, Header.json, Properties.json, Controls/, References/,
  Resources/, Src/ layout, CanvasManifest, packed.json, .msapr metadata,
  PAC CLI pack/unpack, and full troubleshooting reference for PA1001/PA2106/PA2110.
  Use when: creating or repairing .msapp files, packing/unpacking canvas apps,
  troubleshooting PAC CLI errors, building .msapp from YAML sources, or
  understanding the .msapp internal file format.
applyTo: '**/*.msapp'
user-invocable: false
---

# MSAPP Builder Skill

Complete reference for creating, packing, unpacking, and troubleshooting Power Apps `.msapp` files from VS Code.

## 1. What Is an .msapp File?

A `.msapp` file is a **ZIP archive** (rename to `.zip` to inspect/extract) that contains a Power Apps canvas app. It has two possible structures:

- **Legacy format** (no `Src/` folder) — older apps without source code support
- **Source Code v3.0 format** (with `Src/` folder) — the only active format, supports `.pa.yaml` source files

## 2. Internal File Structure

```
<AppName>.msapp (ZIP archive)
├── Header.json                          # App version metadata
├── Properties.json                      # App identity, layout, preview flags
├── packed.json                          # Pack metadata / PAC CLI info
├── AppCheckerResult.sarif               # Validation results (SARIF)
├── Controls/
│   ├── 1.json                           # Control definitions (threshold-based IDs)
│   ├── 4.json
│   └── ...
├── References/
│   ├── Themes.json                      # {CurrentTheme, CustomThemes}
│   ├── DataSources.json                 # {DataSources: [...]}
│   ├── ModernThemes.json                # {Themes: [{EntityName, ThemeName}]}
│   ├── Resources.json                   # {Resources: [Name, Schema, Type, ...]}
│   └── Templates.json                   # {UsedTemplates, PcfTemplates}
├── Resources/
│   └── PublishInfo.json                 # AppName, BackgroundColor, PublishTarget, etc.
└── Src/                                 # Source Code v3.0 layout
    ├── App.pa.yaml                      # App-level YAML (Properties, OnStart, StartScreen, Theme)
    ├── EditorState.pa.yaml              # ScreensOrder list
    ├── <ScreenName>.pa.yaml             # One per screen — Screens > Name > Properties + Children
    └── cmp<ComponentName>.pa.yaml       # Canvas components
```

### 2.1 Key Files Detail

#### Header.json
```json
{
  "DocVersion": "1.349",
  "MinVersionToLoad": "1.349",
  "MSAppStructureVersion": "2.4.0",
  "LastSavedDateTimeUTC": "04/26/2026 18:28:10",
  "AnalysisOptions": {
    "DataflowAnalysisEnabled": true,
    "DataflowAnalysisFlagStateToggledByUser": false
  }
}
```

#### Properties.json (key fields)
- `Author` — Creator display name
- `Name` — App name (GUID or friendly)
- `Id` — App GUID
- `FileID` — File GUID
- `LocalConnectionReferences` — Connection references
- `LocalDatabaseReferences` — Data source references
- `LibraryDependencies` — Component library dependencies
- `AppPreviewFlagsMap` — Preview feature flags
- `DocumentLayoutWidth/Height` — Canvas dimensions
- `DocumentLayoutOrientation` — Portrait/Landscape
- `DocumentLayoutScaleToFit` — Boolean
- `DocumentLayoutMaintainAspectRatio` — Boolean
- `OriginatingVersion` — Original version string
- `DocumentAppType` — e.g., "ModernAppType"
- `DocumentType` — e.g., "App"
- `AppCreationSource` — How app was created
- `ParserErrorCount` / `BindingErrorCount` — Error tracking
- `ControlCount` — Total controls
- `DefaultConnectedDataSourceMaxGetRowsCount` — Data row limit

#### packed.json
```json
{
  "PackedStructureVersion": "0.1",
  "LastPackedDateTimeUtc": "2026-06-17T19:40:45Z",
  "PackingClient": { "Name": "Pac CLI", "Version": "2.8.1" },
  "LoadConfiguration": { "LoadFromYaml": true }
}
```

#### PublishInfo.json
```json
{
  "AppName": "My-App",
  "BackgroundColor": "RGBA(0,176,240,1)",
  "PublishTarget": "player",
  "LogoFileName": "",
  "IconColor": "RGBA(255,255,255,1)",
  "IconName": "Edit",
  "PublishResourcesLocally": false,
  "PublishDataLocally": false,
  "UserLocale": "en-US"
}
```

### 2.2 App.pa.yaml Structure
```yaml
App:
  Properties:
    Formulas: "=\r\n      ColorBackground = RGBA(240, 249, 255, 1); ..."
    OnStart: "=\r\n      Set(varColorBackground, ColorBackground); ..."
    StartScreen: =scrScreenName
    Theme: =PowerAppsTheme
```

### 2.3 Screen .pa.yaml Structure
```yaml
Screens:
  scrScreenName:
    Properties:
      Fill: =RGBA(248,250,252,1)
      OnVisible: |-
        =Set(gblVar, value);
        ClearCollect(colItems, ...);
    Children:
      - containerName:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            X: =0
            Y: =0
            Width: =Parent.Width
            Height: =Parent.Height
            LayoutDirection: =LayoutDirection.Vertical
          Children:
            - childControl:
                Control: Button@0.0.45
                Properties:
                  Text: ="Submit"
                  OnSelect: =SubmitForm(formName)
```

### 2.4 EditorState.pa.yaml
```yaml
EditorState:
  ScreensOrder:
    - scrScreen1
    - scrScreen2
```

## 3. Two Methods to Create .msapp Files

### Method A: PAC CLI Pack/Unpack (Recommended)

```powershell
# 1. Download an existing app as template
pac canvas download --name "App Name" --file-name template.msapp

# 2. Unpack to source files
#    (creates Src/App.pa.yaml, Src/*.pa.yaml, .msapr + msapp/ with JSON files)
pac canvas unpack --msapp template.msapp --sources ./workdir --layout SourceCode

# 3. Edit .pa.yaml files

# 4. Pack back to .msapp
pac canvas pack --sources ./workdir --msapp output.msapp --layout SourceCode --overwrite
```

### Method B: Programmatic ZIP Construction (Python)

Use the `scripts/msapp-builder/msapp_builder.py` script which:
1. Takes a `.msapr` template + `Src/` directory with `.pa.yaml` files
2. Auto-generates Header.json, Properties.json, packed.json, PublishInfo.json
3. Creates Controls/ JSON stubs
4. Generates References/ files
5. Produces a valid `.msapp` ZIP

## 4. .msapr File Format (PAC CLI Pack Metadata)

When unpacking with `--layout SourceCode`, PAC CLI generates a `.msapr` file alongside the `Src/` folder. This ZIP file contains:

```
<appname>.msapr (ZIP archive)
├── msapr-header.json                    # {MsaprStructureVersion, UnpackedConfiguration: {ContentTypes: ["PaYamlSourceCode"]}}
└── msapp/                               # Copy of app's JSON structure (Controls/, References/, etc.)
    ├── Header.json
    ├── Properties.json
    ├── Controls/1.json
    ├── References/Themes.json
    ├── Resources/PublishInfo.json
    └── packed.json
```

**To pack using PAC CLI**, both `Src/` AND `.msapr` must be at the sources directory root:
```
workdir/
├── .msapr                                # ← required for pack
├── Src/
│   ├── App.pa.yaml
│   ├── EditorState.pa.yaml
│   ├── Screen1.pa.yaml
│   └── cmpComponent.pa.yaml
```

## 5. .pa.yaml Schema (v3.0) Rules

### Root Nodes
| Node | Required | Description |
|------|----------|-------------|
| `App` | Yes | App-level properties (StartScreen, Theme) |
| `Screens` | Yes | Unordered map of screen definitions |
| `ComponentDefinitions` | No | Canvas component definitions |
| `DataSources` | No | Data source/connector references |
| `EditorState` | No | Screens order for Studio |

### Control Instance Schema
```yaml
<ControlName>:
  Control: <Namespace/Type@version>   # Required — type ID with optional version pin
  Variant: <VariantName>              # Optional — alters defaults/layout
  Properties:                         # Optional — Power Fx key-value map
    <Property>: =<PowerFxExpr>
  Children:                           # Optional — for containers/galleries/forms
    - <ChildName>:
        Control: ...
```

### Critical YAML Rules
1. **Properties values use `=` prefix** for Power Fx expressions
2. **`Control` and `Variant` do NOT take Power Fx** — static identifiers only
3. **ZIndex is implicit** — order in Children array = ascending z-order
4. **No `/* */` comments** — YAML only supports `#` line comments
5. **Indentation:** `Control:` / `Properties:` indented 4 spaces from the dash `-`
6. **Control@version syntax** — e.g., `Button@0.0.45`, `GroupContainer@1.5.0`
7. **Screen files flat in Src/** — no subdirectories allowed

### Allowed ControlTypeId Pattern
```
^([A-Z][a-zA-Z0-9]*/)?[A-Z][a-zA-Z0-9]*(@\d+\.\d+\.\d+)?$
```

## 6. Troubleshooting Error Codes

### PA1001 — YAML Syntax Error
| Symptom | Root Cause | Fix |
|---------|-----------|-----|
| "Named object value cannot be null" | `FillPortions:` property name replaced with spaces | Ensure full property key name exists |
| "While scanning a multiline plain scalar" | `/* */` C-style block comments in YAML | Convert to `#` line comments |
| "Invalid mapping" | Bad indentation | Control/Properties at +4 from `-`, Properties children at +2 from `Properties:` |
| "Cannot load YAML" | Orphan `.pa.yaml` not in EditorState | Add to EditorState ScreensOrder or remove file |

### PA2106 — Control Version Mismatch
| Symptom | Root Cause | Fix |
|---------|-----------|-----|
| "Version not found" | Control@version doesn't match PAC CLI | Downgrade version to match installed CLI (e.g., `2.4.0` → `2.3.2`) |

### PA2110 — Duplicate Control/Screen Names
| Symptom | Root Cause | Fix |
|---------|-----------|-----|
| "Duplicate control name" | Same name in two `Src/*.pa.yaml` files | Rename with screen-specific prefix |
| "Duplicate screen" | Two files defining same screen name | Delete duplicate; keep one canonical file |

### PAC CLI FormatException
| Symptom | Root Cause | Fix |
|---------|-----------|-----|
| FormatException on pack | Missing `.msapr` at sources root | Copy `.msapr` from working unpack |
| FormatException on unpack | Corrupted .msapp file | Re-download from Power Apps Studio |
| "ErrOpeningDocument" | `.msapr` from incompatible app | Use `.msapr` from matching app |

### Pack Success but Import Fails
| Symptom | Root Cause | Fix |
|---------|-----------|-----|
| App opens blank | `EditorState.pa.yaml` missing screen entries | Update ScreensOrder |
| Controls missing | Control JSON mismatch | Re-pack from correct unpack |
| Formula errors | Data sources not referenced | Check DataSources.json |

## 7. Validation Checklist (Before Pack)

- [ ] `.msapr` present at sources root
- [ ] All `.pa.yaml` files flat in `Src/` — no subdirectories
- [ ] `App.pa.yaml` present
- [ ] `EditorState.pa.yaml` lists ALL screens in `ScreensOrder:`
- [ ] No orphan `.pa.yaml` files (every file listed in EditorState)
- [ ] No duplicate control/screen names across files
- [ ] No `/* */` comments — only `#` line comments
- [ ] `StartScreen:` in `App.pa.yaml` references an existing screen name
- [ ] All Control@version strings match installed PAC CLI versions
- [ ] Control/Properties indentation: +4 from `-`, children at +2 from property key
- [ ] `App.pa.yaml` has at least `Properties`, `StartScreen`, `Formulas`, `OnStart`
- [ ] Screen `.pa.yaml` files have `Properties` (Fill, OnVisible) and at least one control in `Children`

## 8. Canvas Authoring MCP Server

For real-time validation against Power Apps Studio:

1. Open app in Power Apps Studio with **Coauthoring** enabled
2. Copy Designer URL from browser
3. Use the Canvas Authoring MCP server to:
   - `compile_canvas` — Validate all `.pa.yaml` files in a directory
   - `list_controls` — Discover available controls
   - `list_data_sources` — List data sources
   - `describe_control` — Get control schema
4. Prerequisites: .NET 10 SDK

## 9. Full Command Reference

### PAC CLI Canvas Commands
```powershell
# List apps in environment
pac canvas list

# Download .msapp
pac canvas download --name "App Name" --file-name app.msapp
pac canvas download --name "App Name" -d ./extracted --file-name app.msapp

# Unpack .msapp → sources
pac canvas unpack --msapp app.msapp --sources ./src --layout SourceCode
pac canvas unpack --msapp app.msapp   # unpacks to app_src/

# Pack sources → .msapp
pac canvas pack --sources ./src --msapp output.msapp --layout SourceCode --overwrite

# Disable YAML loading (use JSON only)
pac canvas pack --sources ./src --msapp output.msapp --disable-load-from-yaml

# Create from connector
pac canvas create --msapp app.msapp --connector-display-name "My Connector"
```

### PowerShell (Manual ZIP)
```powershell
# Extract .msapp
Expand-Archive -Path app.msapp -DestinationPath ./extracted

# Create .msapp from directory
Compress-Archive -Path ./extracted/* -DestinationPath output.msapp
```

### Python (Programmatic)
```python
# See scripts/msapp-builder/msapp_builder.py
from scripts.msapp_builder.msapp_builder import build_msapp
build_msapp(msapr_path="template.msapr", src_dir="./Src", output_path="output.msapp")
```
