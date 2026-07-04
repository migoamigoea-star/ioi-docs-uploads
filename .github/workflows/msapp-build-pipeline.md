# 🏗️ MSAPP Build Pipeline

> **Purpose**: Create, validate, pack, and deploy Power Apps Canvas App `.msapp` files from `.pa.yaml` source files using PAC CLI, Python MSAPP Builder, and Canvas Authoring MCP Server.
>
> **Pipeline**: `@msapp-builder-agent` (Plan) → `@canvas-app-screen-yaml-expert` (Generate screens) → `@msapp-builder-agent` (Build + Validate) → `@canvas-app-screen-yaml-expert` (MCP compile)
>
> **Last Updated**: 2026-06-20

> **Canonical document for pipeline steps and CI.** This file is the single source of truth for the
> build/validate/pack/verify sequence and the GitHub Actions job. For hard validation rules (schema
> details, prohibited patterns, `DataSources:` placement, etc.), see
> [`msapp-builder.instructions.md`](../instructions/msapp-builder.instructions.md) (canonical for rules)
> — don't restate a rule here; link to it instead.

---

## 📋 When to Run This Pipeline

| Trigger                  | Description                                           |
| ------------------------ | ----------------------------------------------------- |
| New Canvas App required  | A new app needs to be created from scratch            |
| New screens added        | After generating new `.pa.yaml` screen files          |
| After editing `.pa.yaml` | Before packing into `.msapp` for Studio import        |
| Before Studio open       | Validate structure to avoid `FormatException` crashes |
| CI/CD deployment         | Building `.msapp` as a deployable artifact            |
| Schema change            | After updating data sources or control versions       |

---

## 🧩 Pipeline Steps

### Step 0: Prerequisites & Template Setup

**Action**: Obtain a valid `.msapr` file and template `.msapp`.

```powershell
# Option A: Download an existing app template from Power Platform
pac auth create --environment https://org.crm.dynamics.com
pac canvas download --name "TemplateApp" --file-name template.msapp

# Option B: Unpack to obtain .msapr + Src/ structure
pac canvas unpack --msapp template.msapp --sources ./work --layout SourceCode --overwrite
# This creates: work/.msapr + work/Src/App.pa.yaml + work/Src/EditorState.pa.yaml + screens
```

**Required inputs**:
- `template.msapp` (or existing `.msapr`) — source for metadata scaffolding
- `.pa.yaml` screen files to pack into the app

---

### Step 1: Prepare Source Files

**Agent**: `@canvas-app-screen-yaml-expert` (or manual editing)

**Input**: Screen `.pa.yaml` files

**Checklist**:

- [ ] `Src/App.pa.yaml` — contains `App:` with `Properties.StartScreen:`, `Properties.Formulas:`, `Properties.OnStart:`
- [ ] `Src/EditorState.pa.yaml` — lists ALL screens in `ScreensOrder:`
- [ ] Screen `.pa.yaml` files — one per screen, flat in `Src/` (no subdirectories)
- [ ] Every screen has:
  - `Screens:` top-level node with screen name
  - `Properties:` with `Fill: =RGBA(...)` and `OnVisible:` (at minimum)
  - `Children:` sequence with at least one control
- [ ] All control names are unique app-wide
- [ ] No `/* */` C-style comments (use `#` only)
- [ ] Control/Variant are static strings (no `=` prefix)
- [ ] All Power Fx properties start with `=`
- [ ] Multi-line Power Fx uses `|-` YAML block scalar

---

### Step 2: Screen Validation — Local Checks

**Action**: Run local validation on the `.pa.yaml` files before packing.

```powershell
# Check for basic issues
python scripts/msapp-builder/msapp_builder.py validate --msapp previous.msapp

# OR, if starting fresh, verify structure manually:

# Check all .pa.yaml files parse as valid YAML
$hasErrors = $false
Get-ChildItem -Path Src/*.pa.yaml | ForEach-Object {
    try {
        $null = Get-Content $_ -Raw | ConvertFrom-Yaml
        Write-Host "✅ Valid YAML: $($_.Name)"
    } catch {
        Write-Host "❌ Invalid YAML: $($_.Name) — $_"
        $hasErrors = $true
    }
}

# Check for duplicate screen names
$screens = Get-ChildItem -Path Src/*.pa.yaml -Exclude App.pa.yaml,EditorState.pa.yaml `
    | ForEach-Object { (Get-Content $_ -Raw | Select-String -Pattern "^Screens:\s*$" -Context 0,1).Context.PostContext[0].Trim().TrimEnd(':') }
$dupes = $screens | Group-Object | Where-Object Count -gt 1
if ($dupes) { Write-Host "❌ Duplicate screens: $($dupes.Name)"; $hasErrors = $true }

# Ensure EditorState contains all screens
$editorState = Get-Content Src/EditorState.pa.yaml -Raw
$screens | ForEach-Object {
    if ($editorState -notmatch [regex]::Escape($_)) {
        Write-Host "❌ Screen '$_' not in EditorState.ScreensOrder"
        $hasErrors = $true
    }
}

if ($hasErrors) { throw "Validation failed — fix errors before packing" }
Write-Host "✅ All local validation checks passed"
```

---

### Step 3: Pack .msapp with PAC CLI

**Action**: Pack the validated sources into an `.msapp` file.

```powershell
pac canvas pack --sources ./work --msapp output.msapp --layout SourceCode --overwrite

# Check exit code
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ pac canvas pack failed with exit code $LASTEXITCODE"
    exit 1
}
Write-Host "✅ Successfully packed: output.msapp"
```

**Debugging pack failures**:

| Symptom              | Likely Cause                                          | Fix                                                          |
| -------------------- | ----------------------------------------------------- | ------------------------------------------------------------ |
| `FormatException`    | Missing `.msapr` at sources root                      | Copy `.msapr` to sources directory root                      |
| `PA1001`             | YAML syntax error (bad indentation, `/* */` comments) | Check indentation, remove C-style comments                   |
| `PA2106`             | Control version mismatch                              | Run pack to detect version; update `@x.y.z` in YAML          |
| `PA2110`             | Duplicate control name                                | Search all `.pa.yaml` files for the name; rename with prefix |
| `ErrOpeningDocument` | `.msapr` from incompatible app version                | Re-download template app from Studio                         |

---

### Step 4: Post-Pack Validation

**Action**: Validate the resulting `.msapp` file structure.

```powershell
# Option A: Python validator
python scripts/msapp-builder/msapp_builder.py validate --msapp output.msapp

# Option B: Manual ZIP inspection
$issues = @()
try {
    $zip = [System.IO.Compression.ZipFile]::OpenRead("output.msapp")
    $names = $zip.Entries.Name
    if ("Header.json" -notin $names) { $issues += "Missing Header.json" }
    if ("Properties.json" -notin $names) { $issues += "Missing Properties.json" }
    if ("packed.json" -notin $names) { $issues += "Missing packed.json" }
    $zip.Dispose()

    if ($issues.Count -gt 0) {
        $issues | ForEach-Object { Write-Host "❌ $_" }
        throw "Validation failed"
    }
    Write-Host "✅ MSAPP structure validation passed"
}
catch {
    Write-Host "❌ Validation error: $_"
    exit 1
}
```

---

### Step 5: Canvas MCP Compilation (Recommended)

**Action**: Validate against the live Canvas Authoring MCP server.

```powershell
# Prerequisite: Configure MCP with a live Studio coauthoring session
# /configure-canvas-mcp  (provide Studio URL when prompted)

# Then use MCP tools:
# 1. compile_canvas — validates all .pa.yaml files against the server
# 2. Fix any errors reported
# 3. sync_canvas — syncs validated sources to Power Apps Studio
```

**MCP Tool Reference**:

| MCP Tool                 | Purpose                            | Required         |
| ------------------------ | ---------------------------------- | ---------------- |
| `list_controls`          | List available controls + versions | Optional         |
| `describe_control`       | Get control properties             | Optional         |
| `compile_canvas`         | Validate .pa.yaml files            | **Yes**          |
| `sync_canvas`            | Sync to Studio coauthoring session | After validation |
| `list_data_sources`      | Verify data sources                | Optional         |
| `get_data_source_schema` | Check table schema                 | Optional         |

---

### Step 6: Open in Power Apps Studio

**Action**: Final verification by opening the `.msapp` in Studio.

```
Power Apps Studio → File → Open → Browse → select output.msapp
```

**Verify in Studio**:
- [ ] All screens appear in correct order
- [ ] All controls render without error
- [ ] Formulas evaluate correctly (no red error indicators)
- [ ] Data sources are connected
- [ ] Navigation between screens works

---

## 🚀 GitHub Actions CI Pipeline

```yaml
name: Build Canvas App MSAPP

on:
  push:
    branches: [main, develop]
    paths:
      - 'canvas-apps/**/Src/*.pa.yaml'
      - 'canvas-apps/**/.msapr'
      - 'scripts/msapp-builder/**'
  pull_request:
    paths:
      - 'canvas-apps/**/Src/*.pa.yaml'

jobs:
  validate-pa-yaml:
    name: Validate .pa.yaml Syntax
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v4

      - name: Check YAML syntax
        shell: pwsh
        run: |
          $errors = 0
          Get-ChildItem -Path . -Filter '*.pa.yaml' -Recurse | Where-Object { $_.DirectoryName -match '\\Src$' } | ForEach-Object {
              try {
                  $null = Get-Content $_ -Raw | ConvertFrom-Yaml
                  Write-Host "✅ $($_.Name)"
              } catch {
                  Write-Host "❌ $($_.Name): $_"
                  $errors++
              }
          }
          if ($errors -gt 0) { throw "$errors YAML files failed validation" }

      - name: Check C-style comments
        shell: pwsh
        run: |
          $matches = Get-ChildItem -Path . -Filter '*.pa.yaml' -Recurse | Where-Object { $_.DirectoryName -match '\\Src$' } | Select-String -Pattern '/\*.*\*/'
          if ($matches) {
              $matches | ForEach-Object { Write-Host "❌ $($_.Path): $($_.Line)" }
              throw "C-style comments found — use # instead"
          }
          Write-Host "✅ No C-style comments found"

  build-msapp:
    name: Pack .msapp from Sources
    runs-on: windows-latest
    needs: validate-pa-yaml
    steps:
      - uses: actions/checkout@v4

      - name: Install PAC CLI
        run: dotnet tool install --global Microsoft.PowerApps.CLI

      - name: Pack .msapp
        shell: pwsh
        run: |
          foreach ($app in (Get-ChildItem -Path 'canvas-apps/*' -Directory)) {
              $sourcesDir = $app.FullName
              if ((Test-Path "$sourcesDir/.msapr") -and (Test-Path "$sourcesDir/Src/App.pa.yaml")) {
                  pac canvas pack --sources $sourcesDir --msapp "$($app.Name).msapp" --layout SourceCode --overwrite
                  Write-Host "✅ Packed: $($app.Name).msapp"
              }
          }

      - name: Validate .msapp structure
        shell: pwsh
        run: |
          Get-ChildItem -Path '*.msapp' | ForEach-Object {
              python scripts/msapp-builder/msapp_builder.py validate --msapp $_.Name
          }

      - name: Upload MSAPP artifacts
        uses: actions/upload-artifact@v4
        with:
          name: canvas-apps-msapp
          path: '*.msapp'
```

---

## 🐛 Error Troubleshooting Reference

### PA1001 — YAML Syntax Error

**Symptoms**: `pac canvas pack` fails immediately with PA1001.

**Common causes**:
- `/* */` C-style comments — YAML does NOT support these
- Tab characters used instead of spaces for indentation
- `FillPortions:` value corrupted by whitespace
- Missing or extra indentation levels
- `#` character in a single-line Power Fx formula

**Fix**:
```powershell
# Find all problematic patterns
Select-String -Path 'Src/*.pa.yaml' -Pattern '/\*'  # C-style comments
Select-String -Path 'Src/*.pa.yaml' -Pattern "`t"   # Tab characters
```

### PA2106 — Version Mismatch

**Symptoms**: `Control: Button@2.4.0` not found — version doesn't exist on the PAC CLI.

**Fix**: Update to a version available in your PAC CLI:
```yaml
# Before (if causing PA2106):
Control: Button@2.4.0

# After (detected via pac canvas pack):
Control: Button@2.3.2
```

### PA2110 — Duplicate Control Name

**Symptoms**: "Name 'X' already exists" error.

**Fix**: Search all `.pa.yaml` files for the duplicate name and rename:
```powershell
Select-String -Path 'Src/*.pa.yaml' -Pattern '^  [a-zA-Z]' | Group-Object Line | Where-Object Count -gt 1
```

### FormatException — PAC CLI Crash

**Symptoms**: `pac canvas pack` crashes without a clear error code.

**Causes & fixes**:
- Missing `.msapr` → copy `.msapr` to sources root
- Corrupted `.msapp` → re-download from Power Apps Studio
- `.msapr` from incompatible version → unpack from a current `.msapp`
- Empty `Src/` directory → ensure at least `App.pa.yaml` exists

---

## 📦 Delivery Artifacts

| Artifact          | Description                       | Format        |
| ----------------- | --------------------------------- | ------------- |
| `output.msapp`    | Packed canvas app                 | Binary ZIP    |
| `output.msapr`    | Companion metadata file           | ZIP           |
| Validation report | List of checks passed/failed      | Console / Log |
| Studio screenshot | Verification in Power Apps Studio | PNG           |

---

## ✅ Quality Gate Checklist

Before marking the build as complete:

- [ ] `.msapr` exists at sources root **and matches this app** (unpacked from this app, or round-tripped from a prior pack of these same sources) — a `.msapr` from a different template app passes "exists" but still fails to pack with a `Controls/` JSON mismatch
- [ ] `Src/App.pa.yaml` has valid `StartScreen:`
- [ ] `Src/EditorState.pa.yaml` lists all screens
- [ ] All screens listed in EditorState exist as `.pa.yaml` files
- [ ] No duplicate control names across all files
- [ ] No duplicate screen names
- [ ] No `/* */` C-style comments
- [ ] YAML indentation follows v3.0 rules
- [ ] Control/Variant strings do NOT use `=` prefix
- [ ] All Power Fx values start with `=`
- [ ] `pac canvas pack` exits with code 0
- [ ] `python msapp_builder.py validate --msapp` passes
- [ ] (Optional) Canvas MCP `compile_canvas` succeeds
- [ ] `.msapp` opens without error in Power Apps Studio
