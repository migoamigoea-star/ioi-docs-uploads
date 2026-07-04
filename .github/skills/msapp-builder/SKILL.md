---
name: msapp-builder
description: >
  Complete reference for programmatically creating, packing, unpacking,
  validating, and troubleshooting Power Apps .msapp files from VS Code.
  Covers internal ZIP structure, .msapr format, Source Code v3.0 (.pa.yaml)
  schema, PAC CLI commands, PA1001/PA2106/PA2110/FormatException errors,
  Canvas MCP server integration, and CI/CD pipeline patterns.
applyTo: '**/*.msapp,**/*.pa.yaml,**/*.msapr,**/*.msapp.yaml'
user-invocable: false
---

# MSAPP Builder — Complete Reference Skill

Authoritative guide for creating Power Apps `.msapp` files programmatically from VS Code,
based on Microsoft Learn documentation, PAC CLI reference, and the Power Apps YAML Schema v3.0.

> **Before packing or hand-editing any `.pa.yaml` content, also apply [pa-yaml-compliance-auditor](../pa-yaml-compliance-auditor/SKILL.md)'s rules (B0–B9)** — it documents the PA1001/PA2106/PA2108 failure patterns (invalid classic-control properties, misplaced `OnVisible`/`HtmlText`, stale modern-control property names) empirically confirmed against this repo's compile errors, plus the latest Microsoft Learn–verified modern-control renames. A `.msapp` that packs cleanly but fails to compile in Studio almost always traces back to one of those rules.
>
> 🆕 **Cross-Reference**: `design/IOI-CANVAS-SCREEN-SPEC.md` is the companion
> Screen Requirement Spec with §26 dedicated to PAC CLI commands — validate,
> pack, unpack, common error table (PA1001-PA2110, FormatException), and bulk
> validation scripts. Read §26 before any PAC CLI operation.

---

## 1. What is an .msapp File?

An `.msapp` file is a **ZIP archive** (rename to `.zip` to inspect its contents) that contains
everything needed to load a canvas app in Power Apps Studio. It is the binary distribution
format for canvas apps.

Starting with **Power Platform Git Integration** (GA Sep 2025), `.msapp` files are no longer
required for source control — `.pa.yaml` files are used directly. However, `.msapp` remains
the standard format for:
- Exporting from / importing to Power Apps Studio
- Distributing apps outside a Dataverse solution
- Solution-based ALM (`.msapp` goes inside the solution zip)
- CI/CD pipelines that need to open the app in Studio

### Official Microsoft Documentation

| Topic | URL |
|-------|-----|
| pac canvas commands | https://learn.microsoft.com/power-platform/developer/cli/reference/canvas |
| Source code files | https://learn.microsoft.com/power-apps/maker/canvas-apps/power-apps-yaml |
| YAML Schema v3.0 | https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/refs/heads/master/schemas/pa-yaml/v3.0/pa.schema.yaml |
| Canvas MCP server | https://learn.microsoft.com/power-apps/maker/canvas-apps/create-canvas-external-tools |
| Git integration | https://learn.microsoft.com/power-platform/alm/git-integration/canvas-apps-git-integration |
| Controls reference | https://learn.microsoft.com/power-apps/maker/canvas-apps/reference-properties |

---

## 2. Internal Structure of an .msapp File

Extract an `.msapp` with `Expand-Archive` or `pac canvas unpack`:

```
MyApp.msapp (ZIP archive)
├── Header.json                 # App version metadata — DocVersion, MinVersionToLoad, MSAppStructureVersion
├── Properties.json             # App identity, layout, preview flags, author, connections
├── packed.json                 # Pack metadata — PackedStructureVersion, LoadConfiguration (LoadFromYaml:true/false)
├── AppCheckerResult.sarif      # App checker results (optional)
├── Controls/{n}.json           # Control definitions with threshold-based numeric IDs
│   └── 1.json                  # Root control index — {"TopParent": "0"}
│   └── 2.json                  # Individual control definitions
├── References/
│   ├── Themes.json             # CurrentTheme + CustomThemes
│   ├── DataSources.json        # All data sources used by the app
│   ├── ModernThemes.json       # Modern control theme definitions
│   ├── Resources.json          # Embedded media resources
│   └── Templates.json          # Used templates + PCF templates
├── Resources/
│   └── PublishInfo.json        # App publish metadata — AppName, IconColor, PublishTarget
└── Src/                        # *** THE SOURCE CODE FILES (source-controllable) ***
    ├── App.pa.yaml             # App-level properties (StartScreen, OnStart, Formulas)
    ├── EditorState.pa.yaml     # ScreensOrder + ComponentDefinitionsOrder for Studio
    ├── ScreenName.pa.yaml      # One .pa.yaml file per screen
    └── Components/
        └── cmpName.pa.yaml     # Canvas component definitions
```

### 2.1 Required Top-Level Files

Every `.msapp` MUST contain these files at the root of the ZIP:

| File | Purpose | Required? |
|------|---------|-----------|
| `Header.json` | App version metadata | **Yes** |
| `Properties.json` | App identity, layout, flags | **Yes** |
| `packed.json` | Pack metadata, YAML load config | **Yes** |
| `Controls/1.json` | Root control index | **Yes** |
| `References/Themes.json` | Theme definitions | **Yes** |
| `References/DataSources.json` | Data source registry | **Yes** |
| `References/ModernThemes.json` | Modern theme registry | **Yes** |
| `References/Resources.json` | Embedded resources list | **Yes** |
| `References/Templates.json` | Template registry | **Yes** |
| `Resources/PublishInfo.json` | Publish metadata | **Yes** |
| `Src/App.pa.yaml` | App root properties | **Yes** |
| `Src/EditorState.pa.yaml` | Editor state / screen order | **Yes** |

### 2.2 Header.json Template

```json
{
  "DocVersion": "1.349",
  "MinVersionToLoad": "1.349",
  "MSAppStructureVersion": "2.4.0",
  "LastSavedDateTimeUTC": "06/20/2026 12:00:00",
  "AnalysisOptions": {
    "DataflowAnalysisEnabled": true,
    "DataflowAnalysisFlagStateToggledByUser": false
  }
}
```

### 2.3 Properties.json Template

```json
{
  "Author": "Author Name",
  "Name": "My App Name",
  "Id": "00000000-0000-0000-0000-000000000000",
  "FileID": "00000000-0000-0000-0000-000000000000",
  "LocalConnectionReferences": {},
  "LocalDatabaseReferences": {},
  "LibraryDependencies": [],
  "AppPreviewFlagsMap": {},
  "DocumentLayoutWidth": 640,
  "DocumentLayoutHeight": 1136,
  "DocumentLayoutOrientation": "Portrait",
  "DocumentLayoutScaleToFit": true,
  "DocumentLayoutMaintainAspectRatio": true,
  "DocumentLayoutLockOrientation": true,
  "ShowStatusBar": false,
  "OriginatingVersion": "2026-04-26T18:28:10Z",
  "DocumentAppType": "ModernAppType",
  "DocumentType": "App",
  "AppCreationSource": "MsAppBuilder",
  "AppDescription": "",
  "ManualOfflineProfileId": "",
  "DefaultConnectedDataSourceMaxGetRowsCount": 500,
  "ContainsThirdPartyPcfControls": false,
  "ParserErrorCount": 0,
  "BindingErrorCount": 0,
  "ControlCount": 0
}
```

### 2.4 packed.json Template

```json
{
  "PackedStructureVersion": "0.1",
  "LastPackedDateTimeUtc": "2026-06-20T12:00:00Z",
  "PackingClient": {
    "Name": "MsAppBuilder",
    "Version": "1.0.0"
  },
  "LoadConfiguration": {
    "LoadFromYaml": true
  }
}
```

> **Critical**: `LoadConfiguration.LoadFromYaml` must be `true` for the app to read
> from `.pa.yaml` files in `Src/`. If `false`, the app ignores YAML and uses JSON controls only.

---

## 3. The .msapr File

The `.msapr` file is a **companion ZIP** created alongside `.msapp` during a `pac canvas unpack`
with `--layout SourceCode`. It is **REQUIRED** by `pac canvas pack` — omitting it causes a
**FormatException crash**.

### 3.1 Internal Structure

```
template.msapr (ZIP archive)
├── msapr-header.json                    # Structure version + unpacked config
│   {
│     "MsaprStructureVersion": "0.1",
│     "UnpackedConfiguration": {
│       "ContentTypes": ["PaYamlSourceCode"]
│     }
│   }
└── msapp/                               # Copy of the .msapp ZIP's JSON metadata
    ├── Header.json
    ├── Properties.json
    ├── Controls/{n}.json
    └── References/*.json
```

### 3.2 How to Get a .msapr

**Method 1 — From PAC CLI unpack** (recommended):
```powershell
pac canvas unpack --msapp TemplateApp.msapp --sources ./work --layout SourceCode
# → produces ./work/.msapr + ./work/Src/
```

**Method 2 — Programmatic creation** (for automated pipelines):
Use the Python script at `scripts/msapp-builder/msapp_builder.py` which reads
an existing `.msapp` and extracts its JSON metadata into a `.msapr` archive.

**Method 3 — Manual creation** by re-packaging the JSON files from a known-good `.msapp`.

### 3.3 .msapr Rules

- The `.msapr` must be in the **root of the sources directory** (same level as `Src/`)
- Its stem (filename without extension) must match the app name
- The `msapr-header.json` must declare `PaYamlSourceCode` as a content type
- Do NOT include `Src/` files inside `.msapr` — they go in the `Src/` directory

---

## 4. Source Code Layout (Src/ directory)

### 4.1 Required Files

```
sources-dir/
├── .msapr                    # REQUIRED for pac canvas pack
└── Src/
    ├── App.pa.yaml           # ALWAYS required
    ├── EditorState.pa.yaml   # ALWAYS required
    ├── Screen1.pa.yaml       # One per screen
    ├── Screen2.pa.yaml
    └── Components/           # Optional — for canvas components
        └── cmpMyComponent.pa.yaml
```

### 4.2 Flat File Rule

**ALL `.pa.yaml` files must be flat in `Src/`** — no subdirectories for screens.

```
✅ GOOD:  Src/Screen1.pa.yaml
✅ GOOD:  Src/Components/cmpWidget.pa.yaml        # Components subdirectory is OK
❌ BAD:   Src/Forms/Screen1.pa.yaml               # Nested directory — will fail
❌ BAD:   Src/Admin/Screen2.pa.yaml               # Nested directory — will fail
```

### 4.3 Orphan File Rule

Every `.pa.yaml` file in `Src/` (except `App.pa.yaml` and `EditorState.pa.yaml`)
MUST have a corresponding entry in `EditorState.pa.yaml` → `ScreensOrder:`.

### 4.4 App.pa.yaml Template

```yaml
App:
  Properties:
    Formulas: "=\r\n      Var1 = Value1; Var2 = Value2\r\n    "
    OnStart: "=\r\n      Set(varX, valueX);\r\n    "
    StartScreen: =scrDefaultScreen
    Theme: =PowerAppsTheme
```

### 4.5 EditorState.pa.yaml Template

```yaml
EditorState:
  ScreensOrder:
    - scrScreen1
    - scrScreen2
```

### 4.6 Screen .pa.yaml Template

```yaml
Screens:
  scrScreenName:
    Properties:
      Fill: =RGBA(248,250,252,1)
      OnVisible: |-       # Multi-line uses YAML block scalar |-
        =Set(gblVar, "value");
        ClearCollect(colItems, ...)
    Children:
      - containerName:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            Width: =Parent.Width
            Height: =Parent.Height
            LayoutDirection: =LayoutDirection.Vertical
```

---

## 5. YAML Schema v3.0 Rules

### 5.1 Root Nodes

Only these top-level nodes are valid in a `.pa.yaml` file:

| Root Node | Required? | Description |
|-----------|-----------|-------------|
| `App` | In App.pa.yaml | App-level properties. StartScreen, BackEnabled, Theme, OnStart, Formulas. |
| `Screens` | In screen files | Unordered map of screens. Each screen has Properties + Children. |
| `ComponentDefinitions` | Optional | Canvas or Command component definitions with custom properties. |
| `DataSources` | Optional | Table (Dataverse/SharePoint) or Actions (connector) references. |
| `EditorState` | In EditorState.pa.yaml | ScreensOrder and ComponentDefinitionsOrder. |

### 5.2 Control Instance Schema

Every control follows this exact structure:

```yaml
[ControlName]:
  Control: [TypeId@Version]     # Required — e.g., Button@2.0.0
  Variant: [VariantName]        # Optional — e.g., AutoLayout, Vertical
  Properties:                   # Optional — Power Fx property values
    [PropertyName]: =[Expr]
  Children:                     # Optional — container/gallery/form controls
    - [ChildName]:
        Control: [TypeId]
```

Rules:
- **`Control` and `Variant` are static strings** — NEVER use `=` prefix
- **Control and Variant do NOT accept Power Fx expressions**
- `Control` supports version pinning via `@x.y.z`: `Button@2.0.0`
- If no version: latest available control version is used
- Property names are **PascalCase**: `FontSize`, `FontWeight`, `LayoutDirection`
- All Power Fx values MUST start with `=`

### 5.3 ControlTypeId Naming

Pattern: `^([A-Z][a-zA-Z0-9]*/)?[A-Z][a-zA-Z0-9]*(@\d+\.\d+\.\d+)?$`

| Pattern Part | Meaning | Example |
|---|---|---|
| `[Namespace]/` | Optional namespace prefix | `MyOrg/CustomButton` |
| `[TypeName]` | PascalCase control name | `Button`, `Gallery`, `ModernTextInput` |
| `@x.y.z` | Optional version pin | `Button@2.0.0`, `ModernText@1.0.0` |

### 5.4 Disallowed TypeIds

| TypeId | Reason |
|--------|--------|
| `AppInfo` | Reserved internal metadata node |
| `HostControl` | Reserved for host embedding |
| `Screen` | Cannot be instanced as a child control |
| `AppTest` / `TestCase` / `TestSuite` | Test Engine only |

### 5.5 YAML Indentation Rules

```
Root:       Screens:                     # 0 spaces
  Screen:     scrScreenName:             # 2 spaces
    Props:      Properties:              # 4 spaces
    Children:     Children:              # 4 spaces
  Item:       - containerName:           # 6 spaces (4 + dash + space)
                  Control: Button@2.0.0  # 10 spaces (6 + 4)
                  Properties:            # 10 spaces
                    Width: =Parent.Width # 12 spaces (10 + 2)
```

**Rule of thumb:**
- `- ItemName:` = 6 spaces indent (under `Children:`)
- `Control:` / `Variant:` / `Properties:` = 10 spaces indent (under `- ItemName:`)
- Property values = 12 spaces indent (under `Properties:`)
- Nested `Children:` → `- ChildName:` = 14 spaces → `Control:` = 18 spaces

### 5.6 Comment Rules

Only `#` line comments are allowed in `.pa.yaml`:

```yaml
# ✅ GOOD — YAML # line comment
# BAD — /* */ C-style comments cause PA1001
- myControl:
    Control: Label@2.5.1
    Properties:
      Text: ="Hello"
```

---

## 6. Power Fx Formula Rules in .pa.yaml

| Rule | Example |
|------|---------|
| All formulas start with `=` | `Text: ="Submit"` |
| Multi-line uses `\|-` block scalar | See below |
| No `\n` escape sequences | Use YAML multiline instead |
| Simple formulas on one line | `Visible: =varShowPanel` |
| Complex formulas need `\|-` | Contains `#` or `:` characters |

```yaml
# Simple — single line
Text: =ThisItem.Title
Visible: =varShowPanel

# Complex — multiline required
OnSelect: |-
  =Set(varLoading, true);
  Patch(MainDB_IT, ThisItem, { CurrentStatus: { Value: "Approved" } });
  Set(varLoading, false)
```

**Never use `\n`, `\t`, or `\r` in Power Fx** — these are not supported escape sequences.
Use YAML multiline block scalars (`|`, `|-`, `|+`) instead.

---

## 7. PAC CLI Commands

### 7.1 pac canvas list

List canvas apps in the current environment:

```powershell
pac canvas list
```

Optional: `--environment <id-or-url>`

### 7.2 pac canvas download

Download a canvas app as `.msapp`:

```powershell
# By name (partial or exact)
pac canvas download --name "MyApp" --file-name MyApp.msapp

# With extraction
pac canvas download --name "MyApp" --file-name MyApp.msapp --extract-to-directory ./extracted

# By App ID
pac canvas download --name "00000000-0000-0000-0000-000000000000"
```

### 7.3 pac canvas unpack

Extract `.msapp` into source files (Preview):

```powershell
# Default extract — uses Experimental layout (deprecated)
pac canvas unpack --msapp MyApp.msapp

# SourceCode layout — produces Src/*.pa.yaml + .msapr (RECOMMENDED)
pac canvas unpack --msapp MyApp.msapp --sources ./work --layout SourceCode

# Overwrite if directory exists
pac canvas unpack --msapp MyApp.msapp --sources ./work --layout SourceCode --overwrite
```

### 7.4 pac canvas pack

Pack source files into `.msapp` (Preview):

```powershell
# Basic pack
pac canvas pack --sources ./work --msapp Output.msapp

# With SourceCode layout (RECOMMENDED)
pac canvas pack --sources ./work --msapp Output.msapp --layout SourceCode

# Overwrite existing
pac canvas pack --sources ./work --msapp Output.msapp --layout SourceCode --overwrite
```

### 7.5 pac canvas create

Generate a canvas app from a custom connector:

```powershell
pac canvas create --msapp Output.msapp --connector-display-name "My Connector"
pac canvas create --msapp Output.msapp --connector-id "00000000-0000-0000-0000-000000000000"
```

### 7.6 Complete Pipeline

```powershell
# 1. Download template app
pac canvas download --name "TemplateApp" --file-name template.msapp

# 2. Unpack to sources
pac canvas unpack --msapp template.msapp --sources ./work --layout SourceCode --overwrite

# 3. Edit .pa.yaml files in VS Code...

# 4. Pack to .msapp
pac canvas pack --sources ./work --msapp output.msapp --layout SourceCode --overwrite

# 5. Open in Power Apps Studio → File > Open > Browse
```

---

## 8. Troubleshooting Common Errors

### PA1001 — YAML Syntax Error

**Cause**: Invalid YAML syntax in `.pa.yaml`.

**Checklist**:
- `/* */` C-style comments → replace with `#`
- Incorrect indentation (see §5.5)
- `FillPortions:` corrupted by whitespace
- Multi-line strings missing proper YAML block scalar (`|` or `|-`)
- Tab characters instead of spaces

### PA2106 — Version Mismatch

**Cause**: Control version string doesn't match installed PAC CLI version.

**Fix**: Run `pac canvas pack` to see the detected version, then update:
```yaml
# Change from (if v2.4.0 not found):
Control: Button@2.4.0
# To (detected version):
Control: Button@2.3.2
```

### PA2110 — Duplicate Name

**Cause**: Two controls with the same name in the same app.

**Fix**: Search all `Src/*.pa.yaml` files for the duplicate name and rename with
a screen-specific prefix.

### FormatException — PAC CLI Crash

**Causes**:
- Missing `.msapr` file at sources root
- Corrupted `.msapp` — re-download from Power Apps Studio
- `ErrOpeningDocument` — `.msapr` from incompatible app version

**Fix**: Ensure `.msapr` exists at the root of the sources directory before packing.

### "component declared in rootcomponents.yml has no source files"

**Cause** (Solution packaging): Canvas app listed in solution `rootcomponents.yml`
but no `.msapp` exists at `canvasapps/<schema-name>/`.

**Effect**: Solution pack succeeds but omits the canvas app component.

**Fix**: Ensure the `.msapp` file exists in the expected component folder.

### Missing Src/App.pa.yaml

**Cause**: The sources directory doesn't contain `Src/App.pa.yaml`.

**Fix**: Every sources directory MUST have `Src/App.pa.yaml` with a valid `StartScreen:`.

### Missing Src/EditorState.pa.yaml

**Cause**: The sources directory doesn't contain `Src/EditorState.pa.yaml`.

**Fix**: Create `Src/EditorState.pa.yaml` with all screens listed in `ScreensOrder:`.

---

## 9. Validation Checklist

Before every `pac canvas pack` or `pac solution pack` operation:

### File Structure
- [ ] `.msapr` file present at sources root directory
- [ ] `Src/App.pa.yaml` exists with valid `StartScreen: =scrScreenName`
- [ ] `Src/EditorState.pa.yaml` exists with ALL screens in `ScreensOrder:`
- [ ] All `.pa.yaml` files flat in `Src/` (no subdirectories)
- [ ] No orphan `.pa.yaml` files not listed in EditorState

### Naming
- [ ] Screen names unique across all `.pa.yaml` files
- [ ] Control names unique app-wide (no duplicates across screens)
- [ ] Reserved names not used: `Parent`, `Self`, `ThisItem`, `ThisRecord`, `App`, `User`

### YAML Syntax
- [ ] No `/* */` C-style comments (use `#` only)
- [ ] Indentation follows v3.0 rules (spaces only, no tabs)
- [ ] `Control:` and `Variant:` are static strings (no `=` prefix)
- [ ] All Power Fx properties start with `=`
- [ ] Multi-line formulas use `|-` YAML block scalar

### Control Versions
- [ ] Control version strings (`@x.y.z`) match installed PAC CLI
- [ ] Screen has at least `Properties` (Fill + OnVisible) and `Children` with ≥1 control

### DataSources
- [ ] All data sources referenced in formulas registered in `DataSources:`
- [ ] DataSource names match actual SharePoint list / connector names

### .msapp Integrity
- [ ] Header.json contains valid DocVersion and MSAppStructureVersion
- [ ] Properties.json has valid Id (GUID), Name, and FileID
- [ ] packed.json has `LoadConfiguration.LoadFromYaml: true`
- [ ] At least `Controls/1.json` exists with `{"TopParent": "0"}`

---

## 10. Canvas Authoring MCP Server

The Canvas Authoring MCP server (preview) enables AI tools to create and edit canvas apps
through a live coauthoring session. Configure it with:

### Setup

1. Open your canvas app in Power Apps Studio
2. Confirm coauthoring is enabled
3. Copy the Power Apps Studio URL from your browser
4. Run `/configure-canvas-mcp` in your AI tool

### Available MCP Commands

| Command | Description |
|---------|-------------|
| `list_controls` | List available controls and their properties |
| `describe_control` | Get details about a specific control |
| `list_apis` | Discover available APIs and data sources |
| `describe_api` | Get details about a specific API |
| `list_data_sources` | List registered data sources |
| `get_data_source_schema` | Get schema for a data source |
| `compile_canvas` | Validate app YAML against the MCP server |
| `sync_canvas` | Sync changes with the live coauthoring session |

### Validation Flow

```
Generate .pa.yaml → compile_canvas (validate) → fix errors → sync_canvas → test in Studio
```

---

## 11. Verified Test Results (2026-06-20)

Real-world testing with **PAC CLI 2.8.1** + **Python 3.13** confirmed:

| Scenario | Result | Notes |
|----------|--------|-------|
| `pac canvas unpack --layout SourceCode` | ✅ Success | Produces `.msapr` + `Src/` with flat screen `.pa.yaml` files |
| `pac canvas pack` (round-trip unpack→pack) | ✅ Success | Same .msapr, same screens — works perfectly |
| `pac canvas pack` (.msapr from different app) | ❌ FAILS | "Found multiple .msapr files" or "invalid sources" — Controls/ JSON mismatch |
| Python builder `build` (from scratch .pa.yaml) | ✅ Success | Creates valid `.msapp` with 13 files, 1 screen |
| Python builder `validate` | ✅ Success | Validates Header.json, Properties.json, packed.json, Src/ |
| Python builder `unpack` | ✅ Success | Unpacks and reports file inventory |
| PAC CLI pack after Python build | ⚠️ Partial | Run `unpack` first to get matching .msapr |

### Key Findings

1. **PAC CLI pack is for round-tripping** — unpack a `.msapp`, edit the `.pa.yaml` files, then repack.
   The `.msapr` carries the app's control metadata and MUST match the screens.

2. **Python builder is for from-scratch creation** — builds a minimal `.msapp` with stub
   Controls/1.json. Works for any screen `.pa.yaml` files.

3. **Hybrid approach** — Python builder to create initial `.msapp` → open in Studio →
   re-download → PAC CLI unpack for a proper `.msapr` → then PAC CLI pack for updates.

4. **Studio validation required** — PAC CLI warns: "Canvas apps packed using yaml SourceCode
   must be validated first by opening the app for edit within the Power Apps studio."

## 12. Programmatic .msapp Creation (Python)

The project has a Python script at `scripts/msapp-builder/msapp_builder.py` that
builds `.msapp` files from `.pa.yaml` sources programmatically.

### CLI Usage

```powershell
# Build .msapp from sources
python scripts/msapp-builder/msapp_builder.py build --src-dir ./work/Src --output myapp.msapp --app-name "MyApp"

# Build with .msapr template
python scripts/msapp-builder/msapp_builder.py build --src-dir ./Src --output output.msapp --msapr template.msapr

# Unpack .msapp for inspection
python scripts/msapp-builder/msapp_builder.py unpack --msapp app.msapp --output-dir ./extracted

# Validate .msapp structure
python scripts/msapp-builder/msapp_builder.py validate --msapp app.msapp
```

### Python API Usage

```python
from msapp_builder import build_msapp, unpack_msapp, validate_msapp

# Build
build_msapp(
    msapr_path="path/to/template.msapr",
    src_dir="./Src",
    output_path="output.msapp",
    app_name="My App",
    author="Author Name",
    app_id="00000000-0000-0000-0000-000000000000"
)

# Validate
issues = validate_msapp("output.msapp")
if issues:
    for issue in issues:
        print(f"VALIDATION: {issue}")
else:
    print("VALIDATION: PASSED")

# Unpack for inspection
summary = unpack_msapp("output.msapp", "./extracted")
print(f"Screens found: {len(summary['screens'])}")
```

---

## 12. CI/CD Pipeline Patterns

### GitHub Actions — Build .msapp from Sources

```yaml
name: Build Canvas App MSAPP

on:
  push:
    branches: [main]
    paths:
      - 'Src/**/*.pa.yaml'
      - '.msapr'

jobs:
  build-msapp:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4

      - name: Install PAC CLI
        run: dotnet tool install --global Microsoft.PowerApps.CLI

      - name: Pack .msapp
        run: pac canvas pack --sources . --msapp output.msapp --layout SourceCode --overwrite

      - name: Validate .msapp structure
        run: python scripts/msapp-builder/msapp_builder.py validate --msapp output.msapp

      - name: Upload artifact
        uses: actions/upload-artifact@v4
        with:
          name: myapp-msapp
          path: output.msapp
```

### Validating Before Every Pack

```powershell
# 1. TypeScript-style validation of .pa.yaml structure
python scripts/msapp-builder/msapp_builder.py validate --msapp previous.msapp

# 2. Check for duplicate screen names
$screens = Get-ChildItem -Path Src/*.pa.yaml -Exclude App.pa.yaml,EditorState.pa.yaml | ForEach-Object { (Select-String -Path $_ -Pattern "^Screens:\s*$" -Context 0,1).Context.PostContext[0].Trim().TrimEnd(':') }
$dupes = $screens | Group-Object | Where-Object Count -gt 1
if ($dupes) { throw "Duplicate screens: $($dupes.Name)" }
Write-Host "✅ All screens unique"

# 3. Ensure EditorState contains all screens
$editorState = Get-Content Src/EditorState.pa.yaml -Raw
$missing = $screens | Where-Object { $editorState -notmatch $_ }
if ($missing) { throw "Missing from EditorState: $($missing)" }
Write-Host "✅ EditorState complete"

# 4. Pack
pac canvas pack --sources . --msapp output.msapp --layout SourceCode --overwrite
```

---

## 13. Quick Reference Card

```
┌─────────────────────────────────────────────────────────────────────┐
│                     MSAPP File Creation Reference                   │
│                                                                     │
│  .msapp = ZIP with: Header.json + Properties.json + packed.json     │
│                    + Controls/ + References/ + Resources/ + Src/    │
│                                                                     │
│  .msapr = Companion ZIP (REQUIRED for pack):                        │
│           msapr-header.json + msapp/ (copy of JSON metadata)        │
│                                                                     │
│  Src/ layout:                                                       │
│    Src/App.pa.yaml            App root properties                    │
│    Src/EditorState.pa.yaml    Screen order list                      │
│    Src/ScreenName.pa.yaml     One per screen (flat, no subdirs)      │
│                                                                     │
│  PAC CLI:                                                           │
│    pac canvas unpack --msapp a.msapp --sources ./s --layout SourceCode
│    pac canvas pack --sources ./s --msapp b.msapp --layout SourceCode │
│                                                                     │
│  Errors: PA1001 (YAML), PA2106 (version), PA2110 (duplicate),       │
│          FormatException (missing .msapr)                           │
│                                                                     │
│  Schema: v3.0 → *.pa.yaml files                                     │
│          Root nodes: App, Screens, ComponentDefinitions,            │
│                     DataSources, EditorState                        │
│          Control/Variant = static strings (no = prefix)              │
│          Properties = Power Fx (must start with =)                   │
└─────────────────────────────────────────────────────────────────────┘
```
