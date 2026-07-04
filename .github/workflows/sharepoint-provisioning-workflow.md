# 🔧 SharePoint Provisioning & Data Source Workflow

> **Purpose**: Provision, extend, or validate SharePoint lists based on Domino form analysis — detecting whether to create a new list, add columns to an existing one, or wire up an extension list. Then register the data source in the code-first Power Apps app.
>
> **Pipeline**: `@domino-migration-agent` → `@power-platform-expert` → `@automate-sharepoint-pnp` (PnP) → `@add-sharepoint` (PAC CLI)
>
> **Last Updated**: 2026-06-06

---

## 📋 Decision Tree

Start here — the decision tree determines which branch to execute.

```
                                ┌──────────────────────────┐
                                │  Domino Form Analyzed     │
                                │  Field inventory ready    │
                                └───────────┬──────────────┘
                                            │
                                            ▼
                            ┌───────────────────────────────┐
                            │  Does MainDB_{Dept} exist?    │
                            │  Check: generated/services/   │
                            │  + .power/schemas/ + PS1      │
                            └───────────┬───────────────────┘
                                        │
              ┌─────────────────────────┼─────────────────────────┐
              │ NO                      │ YES (list exists)       │ YES (needs ext)
              ▼                         ▼                         ▼
    ┌──────────────────┐   ┌────────────────────────┐  ┌──────────────────┐
    │ CREATE NEW LIST  │   │ Do all fields exist?   │  │ CREATE EXT LIST  │
    │ Branch A         │   │ Check: schema vs model │  │ Branch C         │
    └──────┬───────────┘   └───────────┬────────────┘  └──────┬───────────┘
           │                           │                       │
           │              ┌────────────┼────────────┐          │
           │              │ YES        │ NO          │          │
           │              ▼            ▼             │          │
           │     ┌────────────┐ ┌──────────────┐    │          │
           │     │ ALIGN ONLY │ │ ADD COLUMNS  │    │          │
           │     │ Branch B1  │ │ Branch B2    │    │          │
           │     └────────────┘ └──────┬───────┘    │          │
           │                           │            │          │
           └────────────┬──────────────┼────────────┘──────────┘
                        │              │
                        ▼              ▼
              ┌────────────────────────────────────┐
              │  REGISTER DATA SOURCE IN CODE APP  │
              │  Branch D                           │
              │  - power.config.json update         │
              │  - PAC CLI add-data-source          │
              │  - Verify typecheck + build         │
              └────────────────────────────────────┘
```

---

## 🧩 Step-by-Step Pipeline

### Phase 1: Inventory Detection

**Agent**: `@power-platform-expert`

**Goal**: Determine the current state of SharePoint provisioning.

Read the following files to build a complete inventory:

| File / Location | What to Check |
|----------------|---------------|
| `power.config.json` | Existing `connectionReferences` — which departments have data sources? |
| `src/generated/services/` | Existing `MainDB_*Service.ts` — which departments have generated services? |
| `src/generated/models/` | Existing `MainDB_*Model.ts` — which models exist? |
| `.power/schemas/sharepointonline/maindb_*.Schema.json` | Existing SharePoint schemas — what columns are provisioned? |
| `ioicodeapp/scripts/*.ps1` | Existing PnP provisioning scripts — what was already scripted? |
| `src/generated/validators/main-db*-validator.ts` | Existing Zod validators — which departments validated? |

**Output**: A provisioning gap report answering:

```
Department: IT
  MainDB_IT: ✅ EXISTS (service, model, schema, validator)
  MainDB_IT_Ext_Access: ✅ EXISTS
  MainDB_IT_Ext_Assets: ✅ EXISTS
  MainDB_IT_Ext_SAP: ✅ EXISTS (needs SAPAMR routing fields - see TASK-FIX-009)
  MainDB_IT_Ext_Support: ✅ EXISTS
  MainDB_IT_Ext_Docs: ✅ EXISTS
  MainDB_IT_Ext_Infra: ⚠️ SERVICE EXISTS, NO SCHEMA
  MainDB_IT_Ext_Policy: ✅ EXISTS
  ─────────────────────────────────────────
  Missing lists: none
  Missing columns for ___ form: see diff

Department: HR
  MainDB_HR: ✅ EXISTS
  MainDB_HR_Ext_BSD: ✅ EXISTS
  MainDB_HR_Ext_Cafeteria: ✅ EXISTS
  MainDB_HR_Ext_EEN: ✅ EXISTS
  ...

Department: PUR
  MainDB_PUR: ❌ NOT YET PROVISIONED
  ...
```

---

### Phase 2: Schema Diff Analysis

**Agent**: `@domino-migration-agent` + `@power-platform-expert`

**Goal**: Compare Domino form fields against existing SharePoint columns to decide Branch A, B1, B2, or C.

**Input**:
1. Domino form field inventory (from `source/dxl/` or `analysis/domino-field-inventory.json`)
2. SharePoint schema JSON (from `.power/schemas/sharepointonline/maindb_*.Schema.json`)
3. Generated model types (from `src/generated/models/`)

**Diff Matrix**:

```
Form: EAF (IT Department)
Domino Fields:
  EAF_SerialNo (text)
  EAF_Requestor (text)
  EAF_Dept (choice: IT/HR/Fin/Log/Maint/Proc)
  EAF_SystemAffected (text)
  EAF_Description (multi-line text)
  EAF_Priority (choice: Low/Medium/High/Critical)
  EAF_Status (choice: Draft/Submitted/Approved/Rejected)
  EAF_ApprovedBy (person)
  EAF_ApprovedDate (datetime)

SharePoint MainDB_IT Schema (existing columns):
  Title (text)
  FormCode (choice: EAF/ITSSR/PRF/...)
  CurrentStatus (choice: CurrentstatusKey0..70)
  CurrentAction (text)
  RequestorEmail (text)
  ...

Diff Result:
  EAF_SerialNo       → ❌ MISSING in MainDB_IT  → Branch B2 (add column)
  EAF_Requestor      → ❌ MISSING
  EAF_Dept           → ❌ MISSING
  EAF_SystemAffected → ❌ MISSING
  EAF_Description    → ❌ MISSING
  EAF_Priority       → ❌ MISSING  (note: Priority field exists but type mismatch)
  EAF_Status         → Present as CurrentStatus + currentstatus internal mapping
  EAF_ApprovedBy     → ❌ MISSING
  EAF_ApprovedDate   → ❌ MISSING

Decision: BRANCH B2 — Add 8 columns to MainDB_IT
```

---

### Phase 3: Execute Provisioning

#### Branch A — Create New MainDB_{Dept} List

**Agent**: `@automate-sharepoint-pnp` (PnP PowerShell)

**When**: Department has NO existing MainDB list, service, or schema.

**Steps**:

1. **Check prerequisites**
   ```powershell
   Get-Module -ListAvailable PnP.PowerShell
   ```

2. **Connect to SharePoint site**
   ```powershell
   $siteUrl = "https://ioioi.sharepoint.com/sites/ioi-portal-{dept}"
   Connect-PnPOnline -Url $siteUrl -Interactive
   ```

3. **Create the list** (idempotent: skip if exists)
   ```powershell
   $listName = "MainDB_{DEPT}"  # e.g., MainDB_PUR
   $existing = Get-PnPList -Identity $listName -ErrorAction SilentlyContinue
   if (-not $existing) {
       New-PnPList -Title "MainDB_{Dept}" -Template GenericList -Url "lists/maindb_{dept}"
       Write-Host "✅ Created MainDB_{Dept}"
   }
   ```

4. **Add default columns from the standard template**
   ```powershell
   # System columns (always added)
   Add-PnPTextField -List $listName -InternalName "FormCode" -DisplayName "Form Code" -Required
   Add-PnPChoiceField -List $listName -InternalName "CurrentStatus" -DisplayName "Current Status" `
       -Choices @("Draft", "Submitted", "PendingApproval", "Approved", "Rejected", "Completed")
   Add-PnPTextField -List $listName -InternalName "WorkflowStage" -DisplayName "Workflow Stage"
   Add-PnPTextField -List $listName -InternalName "RequestorEmail" -DisplayName "Requestor Email"
   Add-PnPTextField -List $listName -InternalName "RequestorName" -DisplayName "Requestor Name"
   Add-PnPDateTimeField -List $listName -InternalName "SubmittedDate" -DisplayName "Submitted Date"
   Add-PnPBooleanField -List $listName -InternalName "IsLocked" -DisplayName "Is Locked"
   Add-PnPMultiLineTextField -List $listName -InternalName "Remarks" -DisplayName "Remarks"
   ```

5. **Add form-specific columns from Domino field mapping**
   ```powershell
   # From the diff analysis — add all missing fields
   ```

   → [Full column type mapping table below](#-domino-to-sharepoint-column-type-mapping)

6. **Save provisioning script** as `ioicodeapp/scripts/Create-MainDB_{Dept}.ps1`

7. **Register in pipeline controller**
   - Add task to `automation/MASTER_TASK_QUEUE.md`

---

#### Branch B1 — Align Only (no columns needed)

**Agent**: `@power-platform-expert`

**When**: All Domino fields already exist in the SharePoint list (rare — only if list was previously provisioned for this form).

**Steps**:
1. Verify model ↔ schema alignment
2. Verify validator covers all fields
3. Register as "schema validated" in the task queue
4. Proceed to Phase 4 (Register Data Source)

---

#### Branch B2 — Add Columns to Existing List

**Agent**: `@automate-sharepoint-pnp` (PnP PowerShell)

**When**: MainDB_{Dept} exists but is missing some columns.

**Steps**:

1. **Connect to SharePoint site**
   ```powershell
   Connect-PnPOnline -Url "https://ioioi.sharepoint.com/sites/ioi-portal-{dept}" -Interactive
   ```

2. **For each missing column, add idempotently**
   ```powershell
   $listName = "MainDB_{DEPT}"
   foreach ($field in $missingFields) {
       $existing = Get-PnPField -List $listName -Identity $field.internalName -ErrorAction SilentlyContinue
       if (-not $existing) {
           # Use appropriate Add-PnP* cmdlet based on type
           Add-PnPField -List $listName -DisplayName $field.displayName `
               -InternalName $field.internalName -Type $field.sharePointType `
               -Required $field.required -Choices $field.choices
           Write-Host "✅ Added $($field.internalName)"
       } else {
           Write-Host "⏭️  Skipped $($field.internalName) — already exists"
       }
   }
   ```

3. **Update existing PnP script** or create incremental script
4. **Export updated schema** for code app
   ```powershell
   # After provisioning, export the schema for the code app
   .\ioicodeapp\scripts\Export-SharePointSchema.ps1 -ListName $listName
   ```

5. **Update task queue** with provisioning evidence

---

#### Branch C — Create Extension List

**Agent**: `@automate-sharepoint-pnp` (PnP PowerShell)

**When**: Form needs a 1:N child extension list (e.g., Ext_Access, Ext_Support, Ext_SAP).

**Pattern**: `MainDB_{Dept}_Ext_{Feature}`

**Steps**:

1. **Check if extension list already exists** (same idempotent pattern)
2. **Create list** (if not exists)
3. **Add columns**:
   - `ParentID` (text) — links back to MainDB_{Dept} record GUID
   - `FormCode` (choice) — discriminator
   - Form-specific fields from Domino analysis
4. **Register in `SITE_DATA_SOURCE` mapping** in `src/services/main-dbit-site-service.ts` (for IT) or equivalent for other departments
5. **Sync schema** to `.power/schemas/`

---

### Phase 4: Register Data Source in Code App

**Agent**: `@add-sharepoint` / `@add-datasource`

**When**: After SharePoint list/columns are provisioned.

**Steps**:

1. **List existing connections**
   ```bash
   npx power-apps list-connections
   ```

2. **Add the data source** (for a new list)
   ```bash
   npx power-apps add-data-source -a sharepointonline -c <connection-id> \
     -d 'https://ioioi.sharepoint.com/sites/ioi-portal-{dept}' \
     -t 'MainDB_{Dept}'
   ```
   This will:
   - Generate `src/generated/services/MainDB_{DEPT}Service.ts`
   - Generate `src/generated/models/MainDB_{DEPT}Model.ts`
   - Generate `src/generated/validators/main-db{dept}-validator.ts`
   - Update `power.config.json` with table GUID

3. **For extension lists only**: Add each extension list as separate data source
   ```bash
   npx power-apps add-data-source -a sharepointonline -c <connection-id> \
     -d 'https://ioioi.sharepoint.com/sites/ioi-portal-{dept}' \
     -t 'MainDB_{Dept}_Ext_{Feature}'
   ```

4. **Update power.config.json** manually if needed (e.g., site-routing entries)

5. **Verify generated files**
   ```bash
   ls src/generated/services/MainDB_{DEPT}*
   ls src/generated/models/MainDB_{DEPT}*
   ls src/generated/validators/main-db{dept}*
   ```

6. **Typecheck**
   ```bash
   npx tsc --noEmit
   ```

7. **Full build**
   ```bash
   npm run build
   ```

---

### Phase 5: Post-Provisioning Verification

**Agent**: `@power-platform-expert` + `@tdd-red` / `@tdd-green`

**Steps**:

1. **Validator generation** — if `pac code push` didn't generate a Zod validator, create one manually at `src/generated/validators/main-db{dept}-validator.ts` following the pattern in existing validators

2. **Wire site routing** — Update `SITE_DATA_SOURCE` or create equivalent mapping for multi-site support

3. **Integration tests** — Add CRUD tests:
   - Write test (or use `@tdd-red`) for the new list's CREATE/READ/UPDATE/DELETE
   - Run: `npm test -- --testPathPattern="sharepoint"`

4. **Evidence capture** — Save provisioning evidence:
   - Schema export → `.power/schemas/sharepointonline/maindb_{dept}.Schema.json`
   - Provisioning script → `ioicodeapp/scripts/Create-MainDB_{Dept}.ps1`
   - Task queue update → `automation/MASTER_TASK_QUEUE.md`

---

## 📐 Domino-to-SharePoint Column Type Mapping

| Domino Type | SharePoint Internal Type | PnP Cmdlet | Notes |
|-------------|------------------------|------------|-------|
| `text` (255 chars) | `Text` | `Add-PnPTextField` | Default `MaxLength` = 255 |
| `text` (multi-line) | `Note` | `Add-PnPMultiLineTextField` | For descriptions, remarks |
| `rich text` | `Note` + RichText=TRUE | `Add-PnPMultiLineTextField -RichText` | |
| `number` | `Number` | `Add-PnPNumberField` | Use for currency, counts |
| `datetime` | `DateTime` | `Add-PnPDateTimeField` | ISO 8601 format |
| `checkbox` | `Boolean` | `Add-PnPBooleanField` | True/False |
| `dropdown/choice` | `Choice` | `Add-PnPChoiceField` | Pass `-Choices @(...)` |
| `multi-value` | `MultiChoice` | `Add-PnPChoiceField -Multiple` | |
| `names` (person/group) | `User` | `Add-PnPUserField` | SharePoint person picker |
| `attachment` | Not stored in list | N/A | Use document library or `AttachmentIndex_*` pattern |
| `computed` | Skip | N/A | Derived; not stored in list |
| `section` (no field) | Skip | N/A | Layout-only, no column needed |

---

## 📁 Snapshot: Current Provisioning State (as of 2026-06-06)

### Fully Provisioned Departments

| Department | Main List | Ext Lists | Services | Validators | Schema |
|-----------|-----------|-----------|----------|------------|--------|
| **IT** | `MainDB_IT` ✅ | Access, Assets, SAP, Support, Docs, Infra, Policy | ✅ 30+ | ✅ `main-dbit-validator.ts` + 6 ext validators | ✅ 100+ |
| **HR** | `MainDB_HR` ✅ | BSD, Cafeteria, CWR, EEN, EPDU, EPHR, ESF, FTCR, FWWPD, FWWPE, GDSN, HealthInfo, HRApr | ✅ 40+ | ✅ `main-dbhr-validator.ts` | ✅ 30+ |
| **QA** | `MainDB_QA` ✅ | Assessment, CAPA, ChangeControl, HalalCert, IMS, Product, Records | ✅ 12+ | ✅ `main-dbqa-validator.ts` | ✅ 10+ |
| **QC** | `MainDB_QC` ✅ | Lab | ✅ 3+ | ❌ Missing | ✅ 3+ |
| **STR** | `MainDB_STR` ✅ | None | ✅ 2+ | ✅ `main-dbstr-validator.ts` | ✅ 1+ |
| **FIN** | `MainDB_FIN` ⚠️ | None | ⚠️ service only | ✅ `main-dbfin-validator.ts` | ✅ 1+ |
| **PRD** | `MainDB_PRD` ⚠️ | None | ⚠️ service only | ✅ `main-dbprd-validator.ts` | ✅ 1+ |
| **SHE** | `MainDB_SHE` ⚠️ | None | ⚠️ service only | ✅ `main-dbshe-validator.ts` | ✅ 1+ |

### Unprovisioned Departments (Need Branch A)

| Department | Main List | Services | Scripts |
|-----------|-----------|----------|---------|
| **PUR** | `MainDB_PUR` ❌ | ❌ | ❌ |
| **ADMIN** | `MainDB_ADMIN` ❌ | ❌ | ❌ |
| **ENG** | `MainDB_ENG` ❌ | ❌ | ❌ |
| **LOG** | `MainDB_LOG` ❌ | ❌ | ❌ |
| **MKT** | `MainDB_MKT` ❌ | ❌ | ❌ |
| **MTN** | `MainDB_MTN` ❌ | ❌ | ❌ |
| **PBI** | `MainDB_PBI` ❌ | ❌ | ❌ |
| **POM** | `MainDB_POM` ❌ | ❌ | ❌ |
| **PRC** | `MainDB_PRC` ❌ | ❌ | ❌ |
| **RD** | `MainDB_RD` ❌ | ❌ | ❌ |
| **SA** | `MainDB_SA` ❌ | ❌ | ❌ |
| **SEC** | `MainDB_SEC` ❌ | ❌ | ❌ |
| **TD** | `MainDB_TD` ❌ | ❌ | ❌ |
| **WH** | `MainDB_WH` ❌ | ❌ | ❌ |
| **EI** | `MainDB_EI` ❌ | ❌ | ❌ |

---

## 🚀 Quick Start (Per Form)

```
# 1. Analyze the Domino form
@domino-migration-agent analyze EAF from source/dxl/IT/

# 2. Gap analysis — does MainDB_IT have all fields?
@power-platform-expert diff EAF fields vs MainDB_IT schema

# 3a. If new columns needed: provision via PnP
@automate-sharepoint-pnp add columns to MainDB_IT for form EAF

# 3b. If new list needed: create via PnP
@automate-sharepoint-pnp create MainDB_PUR list

# 4. Register in code app
@add-sharepoint add MainDB_PUR as data source

# 5. Verify
npx tsc --noEmit
npm run build
npm test -- --testPathPattern="sharepoint"
```

---

## 🔗 Related Files

| File | Purpose |
|------|---------|
| `.power/schemas/sharepointonline/*.Schema.json` | Exported SharePoint list schemas (96 files) |
| `ioicodeapp/scripts/*.ps1` | PnP PowerShell provisioning scripts (46 scripts) |
| `power.config.json` | Connection references, data sources, table GUIDs |
| `src/generated/services/MainDB_*Service.ts` | Generated SharePoint service wrappers |
| `src/generated/models/MainDB_*Model.ts` | Generated TypeScript model interfaces |
| `src/generated/validators/main-db*-validator.ts` | Zod validation schemas per list |
| `src/services/main-dbit-site-service.ts` | Site-aware CRUD routing (Prai/Johor) |
| `automation/MASTER_TASK_QUEUE.md` | Master task queue with provisioning tasks |
| `automation/BLOCKING_RULES.md` | Global provisioning and build blocking rules |
| `automation/MIGRATION_PIPELINE_CONTROLLER.md` | Task selection and status rules |
| `scripts/sharepoint/` | Additional PnP provisioning scripts |
| `src/hooks/use-sharepoint-config.ts` | SharePoint config hook for dropdowns |
| `src/hooks/use-main-dbit-by-site.ts` | Site-aware data hooks |

---

## ✅ Definition of Done

- [ ] **Gap analysis** completed: Domino fields inventoried vs existing SharePoint columns
- [ ] **Decision** documented: Branch A (new list) / Branch B1 (align only) / Branch B2 (add columns) / Branch C (extension list)
- [ ] **PnP script** created/updated with idempotent provisioning
- [ ] **Schema exported** to `.power/schemas/sharepointonline/`
- [ ] **Data source registered** via PAC CLI or power.config.json update
- [ ] **Generated service, model, validator** exist for the list
- [ ] **`npx tsc --noEmit`** passes
- [ ] **`npm run build`** passes
- [ ] **Integration tests** pass (`npm test -- --testPathPattern="sharepoint"`)
- [ ] **Provisioning evidence** saved (screenshot, schema export, PnP log)
- [ ] **Task queue** updated with provisioning completion record
- [ ] **PnP script** committed to `ioicodeapp/scripts/`
