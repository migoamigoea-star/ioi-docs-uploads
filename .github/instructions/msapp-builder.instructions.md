---
name: msapp-builder
description: >
  Hard rules for creating, packing, unpacking, and repairing Power Apps .msapp
  files from VS Code. Every agent generating or editing .msapp files MUST follow
  these instructions to avoid corruption, PA1001/PA2106/PA2110 errors, and
  FormatException crashes in PAC CLI.
  Based on research from Microsoft Learn — pac canvas docs, Source Code v3.0 YAML
  schema, Canvas MCP server, and Power Platform Git Integration (GA Sep 2025).
applyTo: '**/*.msapp,**/*.pa.yaml,**/*.msapr'
---

# MSAPP Builder Instructions

> **Canonical document for hard rules.** This file is the single source of truth for `.msapp`/`.pa.yaml`
> validation rules, prohibited patterns, required templates, and indentation. For the build/validate/pack
> step sequence and CI job, see [`msapp-build-pipeline.md`](../workflows/msapp-build-pipeline.md) (canonical
> for pipeline steps) — don't restate rules there; link back here instead. [`msapp-builder-workflow.prompt.md`](../prompts/msapp-builder-workflow.prompt.md)
> is a thin pointer to both and should never carry its own copy of a rule or step.

> **Microsoft Learn references**: These instructions are grounded in the following official docs:
> - [pac canvas CLI reference](https://learn.microsoft.com/power-platform/developer/cli/reference/canvas)
> - [View source code files for canvas apps](https://learn.microsoft.com/power-apps/maker/canvas-apps/power-apps-yaml)
> - [Power Apps YAML Schema v3.0](https://raw.githubusercontent.com/microsoft/PowerApps-Tooling/refs/heads/master/schemas/pa-yaml/v3.0/pa.schema.yaml)
> - [Canvas app external tools / MCP server](https://learn.microsoft.com/power-apps/maker/canvas-apps/create-canvas-external-tools)
> - [Power Platform Git Integration](https://learn.microsoft.com/power-platform/alm/git-integration/canvas-apps-git-integration)
>
> **Note**: `pac canvas pack` and `pac canvas unpack` are in **Preview** status and marked
> **deprecated** in the latest CLI. The recommended approach for source control is
> **Power Platform Git Integration** (GA Sep 2025). However, `.msapp` remains essential
> for distribution, CI/CD, Studio import, and solution packaging.

## 1. .msapp File Format Rules

### 1.1 Internal Structure
An `.msapp` file is a ZIP archive. Rename to `.zip` to inspect. The Source Code v3.0 layout contains:

```
.msapp ZIP
├── Header.json           # App version metadata
├── Properties.json       # App identity, layout, preview flags
├── packed.json           # Pack metadata
├── AppCheckerResult.sarif
├── Controls/{n}.json     # Control definitions (threshold-based IDs)
├── References/
│   ├── Themes.json
│   ├── DataSources.json
│   ├── ModernThemes.json
│   ├── Resources.json
│   └── Templates.json
├── Resources/
│   └── PublishInfo.json
└── Src/
    ├── App.pa.yaml                 # ALWAYS required
    ├── EditorState.pa.yaml         # ALWAYS required
    ├── {ScreenName}.pa.yaml        # One per screen
    └── cmp{Component}.pa.yaml      # Canvas components
```

### 1.2 Pack Sources Layout
For `pac canvas pack` with `--layout SourceCode`, the sources directory MUST contain:

```
sources-dir/
├── .msapr                    # REQUIRED — copy from a working unpack
└── Src/
    ├── App.pa.yaml
    ├── EditorState.pa.yaml
    ├── ScreenA.pa.yaml
    └── ScreenB.pa.yaml
```

### 1.3 .msapr Format
The `.msapr` file is itself a ZIP containing:
```
.msapr ZIP
├── msapr-header.json         # {MsaprStructureVersion, UnpackedConfiguration}
└── msapp/                    # Copy of JSON structure
    ├── Header.json
    ├── Properties.json
    ├── Controls/{n}.json
    └── References/*.json
```

## 2. Prohibited Patterns

### ❌ NO nested directories in Src/
```
BAD:  Src/Forms/Screen1.pa.yaml
GOOD: Src/Screen1.pa.yaml
```

### ❌ NO C-style comments in .pa.yaml
```yaml
# BAD — YAML does NOT support /* */ comments:
/* ═══ Header ═══ */
/* Properties section */

# GOOD — use # line comments:
# ═══ Header ═══
# Properties section
```

### ❌ NO orphan .pa.yaml files
Every `.pa.yaml` file in `Src/` (except `App.pa.yaml` and `EditorState.pa.yaml`) must have a corresponding entry in `EditorState.pa.yaml` → `ScreensOrder:`.

### ❌ NO duplicate control/screen names
All screen names across all `.pa.yaml` files must be unique. All control names within a screen must be unique.

### ❌ NO duplicate screen files
Two `.pa.yaml` files defining the same screen name (even with different filenames) cause PA2110.

### ❌ NO missing `.msapr`
`pac canvas pack` will crash with FormatException if `.msapr` is missing.

### ❌ NO inline `=` with missing property for `Control`/`Variant`
`Control` and `Variant` are static identifiers — never use `=` prefix.

## 3. Required File Templates

### App.pa.yaml Structure
```yaml
App:
  Properties:
    Formulas: "=\r\n      Var1 = Value1; Var2 = Value2\r\n    "
    OnStart: "=\r\n      Set(varX, valueX);\r\n    "
    StartScreen: =scrDefaultScreen
    Theme: =PowerAppsTheme
```

### Screen .pa.yaml Structure
```yaml
Screens:
  scrScreenName:
    Properties:
      Fill: =RGBA(248,250,252,1)
      OnVisible: |-
        =Set(gblVar, "value");
        ClearCollect(colItems, ...);
    Children:
      - containerName:
          Control: GroupContainer@1.5.0
          Variant: AutoLayout
          Properties:
            Width: =Parent.Width
            Height: =Parent.Height
            LayoutDirection: =LayoutDirection.Vertical
```

### EditorState.pa.yaml Structure
```yaml
EditorState:
  ScreensOrder:
    - scrScreen1
    - scrScreen2
```

## 4. YAML Indentation Rules

Verified against a real screen file in this repo (`it-forms/Src/scrIT_PRF_New-improved.pa.yaml`):

```yaml
Screens:                          #  0 indent
  scrScreenName:                  #  2 indent
    Properties:                   #  4 indent (sibling of Children:)
      Fill: =RGBA(...)            #  6 indent
    Children:                    #  4 indent (sibling of Properties:)
      - containerName:            #  6 indent (dash + space counts as the item's indent)
          Control: GroupContainer@1.5.0   # 10 indent (item indent + 4)
          Variant: AutoLayout              # 10 indent
          Properties:                      # 10 indent
            Width: =Parent.Width            # 12 indent (10 + 2)
          Children:                         # 10 indent (sibling of Control/Variant/Properties)
            - nestedChildName:               # 12 indent
                Control: Label@2.5.1          # 16 indent (item indent + 4)
```

**Rule of thumb:**
- `Properties:` and `Children:` are siblings at the same indent, one level under their parent (screen or control).
- `- ItemName:` (a `Children:` list item) sits 2 spaces deeper than `Children:` itself.
- `Control:` / `Variant:` / `Properties:` / nested `Children:` sit 4 spaces deeper than their owning `- ItemName:` line.
- Property values under `Properties:` sit 2 spaces deeper than `Properties:`.
- Each additional nesting level (a control inside a control's `Children:`) repeats this same +2/+4 pattern.

## 5. Power Fx Formula Rules

- All expressions in `.pa.yaml` must be prefixed with `=`
- Multi-line formulas use `|-` YAML block scalar
- Control/Variant are NOT Power Fx — they are static strings
- Property names are PascalCase
- Property values use Power Fx syntax

## 6. Before Every Pack → Validation Checklist

- [ ] `.msapr` file present at sources root **AND** sourced from this same app (unpacked from this app's own `.msapp`, or round-tripped from a prior pack of these sources) — a `.msapr` borrowed from a different template app will fail with a `Controls/` JSON mismatch even though it "exists" (see §10)
- [ ] `Src/App.pa.yaml` exists with valid StartScreen
- [ ] `Src/EditorState.pa.yaml` exists with all screens in ScreensOrder
- [ ] All screen `.pa.yaml` files flat in `Src/` (no subdirs)
- [ ] No duplicate screen names across files
- [ ] No duplicate control names across files (PA2110)
- [ ] No `/* */` comments (PA1001)
- [ ] All Control@version strings match installed PAC CLI (PA2106)
- [ ] `Control:` / `Properties:` properly indented (PA1001)
- [ ] No orphan `.pa.yaml` files not listed in EditorState
- [ ] `App.pa.yaml` references `StartScreen:` that exists
- [ ] Each screen has `Properties` (at least `Fill` and `OnVisible`) and `Children` with ≥1 control

## 7. Troubleshooting Quick Reference

### Error: PA1001 (YAML Syntax)
- Check for `/* */` comments → replace with `#`
- Check indentation (see §4 above)
- Check `FillPortions:` not corrupted by whitespace
- Check multi-line strings use proper YAML block scalars (`|` or `|-`)

### Error: PA2106 (Version Mismatch)
- `Control: Button@2.4.0` → may need `Button@2.3.2`
- Run `pac canvas pack` to detect version

### Error: PA2110 (Duplicate Name)
- Search all `Src/*.pa.yaml` for the offending name
- Rename with screen-specific prefix

### Error: FormatException (PAC CLI)
- Missing `.msapr` at sources root
- Corrupted `.msapp` → re-download from Power Apps Studio
- `ErrOpeningDocument` → `.msapr` from incompatible app

## 8. DataSources Configuration

When your app references SharePoint lists, Dataverse tables, or connectors, you MUST
declare them in the `DataSources:` **root node, in `App.pa.yaml` only** — never in a
screen file. `DataSources` is a top-level node (sibling of `App` and `Screens`), so it
has no meaning when placed inside an individual screen's `.pa.yaml`; Studio will not
read it there and the schema will not be satisfied.

### SharePoint Table DataSource Example (verified against `pa.schema.yaml`)

```yaml
DataSources:
  MainDB_IT:
    Type: Table
    ConnectorId: sharepointonline
    Parameters:
      TableLogicalName: MainDB_IT
```

### DataSource Naming

- The DataSource name in YAML must match the name used in Power Fx formulas
- SharePoint lists: use the list display name
- Connectors: use the connection display name
- Names are case-sensitive

## 9. Canvas MCP Server Validation (Preview)

The Canvas Authoring MCP server enables live validation and sync with Power Apps Studio.
This is the **recommended way to validate `.pa.yaml` files** before committing.

### MCP Server Setup

```powershell
# 1. Open app in Power Apps Studio, confirm coauthoring enabled
# 2. Copy the Studio URL from your browser
# 3. Configure MCP in VS Code:
/configure-canvas-mcp   # Provide the Designer URL when prompted
```

### MCP Validation Workflow

```
1. Generate/edit .pa.yaml files in VS Code
2. compile_canvas  →  validates against live MCP server
3. Fix errors (auto-fix by re-running generation)
4. sync_canvas     →  syncs changes to Power Apps Studio
5. Test in Studio
```

### Available MCP Tools

| Tool | Purpose |
|------|---------|
| `list_controls` | Discover available controls and versions |
| `describe_control` | Get control properties and variants |
| `list_apis` | Discover available connectors/APIs |
| `list_data_sources` | List registered data sources |
| `get_data_source_schema` | Get table/field schema |
| `compile_canvas` | Validate YAML against live server |
| `sync_canvas` | Sync changes to Studio coauthoring session |

## 10. Full Workflow — From Scratch to Studio

> **IMPORTANT — Verified 2026-06-20 with PAC CLI 2.8.1 + Python 3.13:**
> - ✅ PAC CLI unpack (`--layout SourceCode`) — produces `.msapr` + `Src/` with screens
> - ✅ PAC CLI pack — works for **round-tripping** (repacking unpacked sources)
> - ❌ PAC CLI pack — **FAILS** with `.msapr` from a different app (Controls/ JSON mismatch)
> - ✅ Python builder (`msapp_builder.py`) — works for **from-scratch** creation
> - ✅ PAC CLI pack after Python builder — works if you first unpack the Python-built `.msapp`

### A. Using Python Builder (recommended for from-scratch)

```powershell
# Build from scratch using Python script
python scripts/msapp-builder/msapp_builder.py build ^
    --src-dir ./src_dir ^
    --output output.msapp ^
    --app-name "MyApp" ^
    --author "Author Name"

# Validate the structure
python scripts/msapp-builder/msapp_builder.py validate --msapp output.msapp

# Unpack to inspect
python scripts/msapp-builder/msapp_builder.py unpack --msapp output.msapp --output-dir ./extracted

# Optional: After Python build, can use PAC CLI for round-trip
pac canvas unpack --msapp output.msapp --sources ./pac-roundtrip --layout SourceCode
pac canvas pack --sources ./pac-roundtrip --msapp output_v2.msapp --layout SourceCode --overwrite
```

**NOTE**: `--src-dir` must point to the directory that **contains** the `Src/` folder, not to `Src/` itself.
Example: if your files are at `./work/Src/App.pa.yaml`, then pass `--src-dir ./work`.

### B. Using PAC CLI (for round-tripping existing apps)

```powershell
# 1. Download a template app to get .msapr + structure
pac canvas download --name "TemplateApp" --file-name template.msapp

# 2. Unpack to sources with SourceCode layout
pac canvas unpack --msapp template.msapp --sources ./work --layout SourceCode --overwrite

# 3. Edit .pa.yaml files in VS Code...

# 4. Pack to .msapp (works because .msapr matches the screens)
pac canvas pack --sources ./work --msapp output.msapp --layout SourceCode --overwrite

# 5. Open in Power Apps Studio → File > Open > Browse → select output.msapp
```

### C. Hybrid — PAC CLI unpack template, then Python builder

```powershell
# 1. Unpack an existing app to get a reference .msapr
pac canvas unpack --msapp template.msapp --sources ./reference --layout SourceCode

# 2. Copy the .msapr file for Python builder (optional)
cp ./reference/AppName.msapr ./mynewapp.msapr

# 3. Create new .pa.yaml files in ./newapp/Src/
#    (App.pa.yaml, EditorState.pa.yaml, Screens)

# 4. Build with Python builder
python scripts/msapp-builder/msapp_builder.py build ^
    --src-dir ./newapp ^
    --output mynewapp.msapp ^
    --app-name "MyNewApp"

# 5. Validate
python scripts/msapp-builder/msapp_builder.py validate --msapp mynewapp.msapp
```

### D. Using Canvas MCP + Studio (preview — for live sync)

```
1. /configure-canvas-mcp (paste Studio URL)
2. Generate screens as .pa.yaml files
3. compile_canvas (auto-fix errors)
4. sync_canvas (push to Studio)
5. Preview and iterate in Studio
```

## 11. Programmatic .msapp Creation (Python)

Use `scripts/msapp-builder/msapp_builder.py` to build .msapp files from scratch.
This is the **recommended approach** for creating new apps without a pre-existing template.

### CLI Usage

```powershell
python scripts/msapp-builder/msapp_builder.py build --src-dir <dir> --output <file> [--app-name <name>] [--author <author>] [--app-id <guid>]
python scripts/msapp-builder/msapp_builder.py validate --msapp <file>
python scripts/msapp-builder/msapp_builder.py unpack --msapp <file> --output-dir <dir>
```

### Python API

```python
from scripts.msapp_builder.msapp_builder import build_msapp, validate_msapp, unpack_msapp

# Build a complete .msapp
build_msapp(
    src_dir="./src_dir",        # Directory containing Src/ subfolder
    output_path="output.msapp", # Output path
    app_name="My App",
    author="Author Name",
    app_id=None                 # Auto-generated GUID if None
)

# Validate the result
issues = validate_msapp("output.msapp")
if issues:
    for issue in issues:
        print(f"❌ {issue}")
else:
    print("✅ MSAPP validation passed")

# Inspect structure
summary = unpack_msapp("output.msapp", "./extracted")
print(f"Screens: {len(summary['screens'])}, Src: {summary['has_src']}")
```

### What the Python Builder Creates

The builder constructs a complete `.msapp` from templates:
- `Header.json` — App version metadata (DocVersion, MSAppStructureVersion)
- `Properties.json` — App identity (Name, Author, Id, FileID, layout)
- `packed.json` — Pack metadata with `LoadFromYaml: true`
- `Controls/1.json` — Root control stub `{"TopParent": "0"}`
- `References/Themes.json`, `DataSources.json`, `ModernThemes.json`, `Resources.json`, `Templates.json`
- `Resources/PublishInfo.json` — Publish metadata
- `Src/` — All your `.pa.yaml` files copied in
- `.msapr` — Generated alongside the `.msapp` for future PAC CLI round-tripping

### Known Limitation

The Python builder creates a **minimal** `.msapp` — it has stub Controls/ JSON and no real control definitions.
Open the `.msapp` in Power Apps Studio to have it fully "baked" with proper control metadata.
After opening in Studio, you can re-download and unpack with PAC CLI for a complete round-trip.
