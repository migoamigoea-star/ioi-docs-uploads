---
name: sharepoint-schema-extract
description: 'Extract SharePoint list schemas from live SharePoint using PnP PowerShell, compare against generated sources, and update power.config.json / schemas / generated services. Config-driven: reads tenant ID, site URLs, and list names from environment-config files.'
---

# SharePoint Schema Extraction & Sync — End-to-End Execution

**Goal**: Live SharePoint list schemas extracted via PnP PowerShell, compared against current `.power/schemas/sharepointonline/` and generated services, with `power.config.json` and data source registrations updated where drift is found.

**Config source**: Values read from `ioicodeapp/config/environment-config.template.json` (or `environment-config.ps1` if created). Tenant ID: `c6f6218b-5ff2-48b5-9114-f89da23caadb`. Environment ID: `3ab52b84-ef8c-ef0d-8117-ae5b0ae39504`.

Paste the entire block for the current phase into Copilot Chat. Complete one phase before moving to the next.

---

## Phase 1: Load Config & Select Department

```
Phase 1 → Read ioicodeapp/config/environment-config.template.ps1 to get SharePoint site URLs and list names. Choose ONE department: IT, HR, SHE, QA, FIN, PRD, STR
```

**Config variables available**:
- Sites: `ioi-portal-it`, `ioi-portal-hr`, `ioi-portal-str`, `ioi-portal-qa`, `ioi-portal-fin`, `ioi-portal-prd`, `ioi-portal-she`
- Main lists: `MainDB_IT`, `MainDB_IT_JHR`, `MainDB_HR`, `MainDB_FIN`, `MainDB_PRD`, `MainDB_QA`, `MainDB_SHE`, `MainDB_STR`
- Extension lists: per-department `MainDB_{Dept}_Ext_*`
- Tenant ID: `c6f6218b-5ff2-48b5-9114-f89da23caadb`

**Hand off**: Selected dept, site URL, main list name, extension list names.

---

## Phase 2: Connect & Export Live Schema via PnP PowerShell

```
Phase 2 → Use PnP PowerShell to connect to the selected SharePoint site and export the full schema (all fields, types, choices, required flags) for the main list and all extension lists
```

```powershell
# Load config
$configPath = "ioicodeapp/config/environment-config.template.ps1"
. $configPath

# Map dept to site URL
$siteMap = @{
    "IT" = $script:IOI_SHAREPOINT_IT_URL
    "HR" = $script:IOI_SHAREPOINT_HR_URL
    "STR" = $script:IOI_SHAREPOINT_STR_URL
    "QA" = $script:IOI_SHAREPOINT_QA_URL
    "FIN" = $script:IOI_SHAREPOINT_FIN_URL
    "PRD" = $script:IOI_SHAREPOINT_PRD_URL
    "SHE" = $script:IOI_SHAREPOINT_SHE_URL
}
$siteUrl = $siteMap["{Dept}"]
$outputDir = "docs/sharepoint-schemas/{Dept}"

# Connect
Connect-PnPOnline -Url $siteUrl -Interactive

# Export all lists matching MainDB_{Dept}
$lists = Get-PnPList | Where-Object { $_.Title -like "MainDB_{Dept}*" }
mkdir -p $outputDir

foreach ($list in $lists) {
    $fields = Get-PnPField -List $list
    $schema = @{
        ListTitle = $list.Title
        ListId = $list.Id
        ItemCount = $list.ItemCount
        Fields = $fields | Select-Object Title, InternalName, TypeAsString, Required, Hidden, ReadOnlyField, Choices, DefaultValue, MaxLength
    }
    $schema | ConvertTo-Json -Depth 3 | Out-File "$outputDir/$($list.Title).schema.json"
    Write-Host "Exported: $($list.Title) ($($fields.Count) fields)"
}
```

**Hand off**: Exported JSON schema files at `docs/sharepoint-schemas/{Dept}/*.schema.json`.

---

## Phase 3: Compare Against Generated Sources

```
Phase 3 → Diff the live schema against current .power/schemas/sharepointonline/ files and generated models. Identify: missing fields, type mismatches, added/removed columns, choice value drift
```

Locations to compare:
- Live: `docs/sharepoint-schemas/{Dept}/*.schema.json`
- Existing schemas: `ioicodeapp/powerapps-mirror/apps/ioi-platform/.power/schemas/sharepointonline/*.Schema.json`
- Generated models: `ioicodeapp/powerapps-mirror/apps/ioi-platform/src/generated/models/`
- Generated hooks: `ioicodeapp/powerapps-mirror/apps/ioi-platform/src/generated/hooks/`

**Diff checklist per list**:
1. Fields in live but missing from .Schema.json → ADD
2. Fields in .Schema.json but removed from live → REMOVE or note as legacy
3. Type mismatches (e.g., Choice vs Text, Number vs Currency) → UPDATE
4. Choice value lists diverged → UPDATE
5. Required/optional flags differ → UPDATE
6. MaxLength values differ → UPDATE

**Hand off**: `docs/sharepoint-schemas/{Dept}/drift-report.md` with findings.

---

## Phase 4: Update .power/schemas/sharepointonline/ JSON

```
Phase 4 → Update the .Schema.json files under .power/schemas/sharepointonline/ to match the live schema for any fields identified as drifted in Phase 3
```

For each drifted field:
- Add missing fields with correct type, required flag, choices
- Update changed field types
- Remove fields that no longer exist in SharePoint

**Hand off**: Updated `.power/schemas/sharepointonline/{listName}.Schema.json` files.

---

## Phase 5: Regenerate Data Sources (PAC CLI)

```
Phase 5 → Re-register data sources via PAC CLI so the generated services/models/hooks reflect the updated schema
```

```powershell
# Navigate to the app
cd ioicodeapp/powerapps-mirror/apps/ioi-platform

# Remove then re-add the SharePoint data source for the updated list(s)
pac data-source remove --data-source maindb_{dept}
pac data-source add --data-source maindb_{dept} --list-id {list-guid} --site-url {siteUrl}
```

**Hand off**: Updated `power.config.json` with refreshed data source registrations.

---

## Phase 6: Regenerate Services, Models & Hooks

```
Phase 6 → Run PAC CLI code generation to regenerate models, hooks, and services from the updated schemas
```

```powershell
# From the app directory
pac code generate --power-config power.config.json --output-dir src/generated
```

**Hand off**: Regenerated files under `src/generated/models/`, `src/generated/hooks/`, `src/generated/services/`.

---

## Phase 7: TypeScript Compile Check

```
Phase 7 → Run tsc --noEmit to verify the regenerated code compiles cleanly with the rest of the app
```

```powershell
cd ioicodeapp/powerapps-mirror/apps/ioi-platform
npx tsc --noEmit
```

**Done when**: `tsc --noEmit` exits with code 0. If errors, fix type mismatches in form schemas or component code.

---

## PnP PowerShell Quick Reference

| Task | Command |
|------|---------|
| Connect to site | `Connect-PnPOnline -Url $url -Interactive` |
| List all lists | `Get-PnPList \| Select Title, Id, ItemCount` |
| Get list fields | `Get-PnPField -List $list \| Select InternalName, Title, TypeAsString, Required` |
| Get list schema JSON | `Get-PnPList -Identity $name \| Get-PnPProvisioningTemplate -Handlers Fields` |
| Export to JSON | `$data \| ConvertTo-Json -Depth 3 \| Out-File path.json` |
| Check field exists | `Get-PnPField -List $list -Identity $name -ErrorAction SilentlyContinue` |

## Config File Reference

| Variable | Source | Value |
|----------|--------|-------|
| Tenant ID | environment-config.ps1 | `c6f6218b-5ff2-48b5-9114-f89da23caadb` |
| Environment ID | power.config.json | `3ab52b84-ef8c-ef0d-8117-ae5b0ae39504` |
| App ID | power.config.json | `26fddd33-46a8-43ae-a1f2-e90fa3b003bf` |
| PnP Client ID | environment-config.ps1 | `21898567-7d8f-4634-846d-fd4cf7b185db` |
| Site URLs | environment-config.ps1 | `https://ioioi.sharepoint.com/sites/ioi-portal-{dept}` |

## Output Files

| Artifact | Location |
|----------|----------|
| Live schema exports | `docs/sharepoint-schemas/{Dept}/*.schema.json` |
| Drift report | `docs/sharepoint-schemas/{Dept}/drift-report.md` |
| Updated .power schemas | `.power/schemas/sharepointonline/*.Schema.json` |
| Regenerated models | `src/generated/models/*.ts` |
| Regenerated hooks | `src/generated/hooks/*.ts` |
| Updated power.config.json | `power.config.json` |
