# 🔄 SharePoint Validation Workflow

> **Purpose**: Validate SharePoint list schemas, CRUD operations, data integrity, error handling, and workflow integration across all IOI departments using the agent pipeline.
>
> **Pipeline**: `@power-platform-expert` → `@specification` → `@tdd-red` → `@tdd-green` → `@tdd-refactor`
>
> **Last Updated**: 2026-06-06

---

## 📋 When to Run This Workflow

Run this workflow when any of the following occur:

| Trigger                         | Description                                                            |
| ------------------------------- | ---------------------------------------------------------------------- |
| New SharePoint list provisioned | After running `automation/` provisioning scripts for a new department  |
| Generated services updated      | After `pac code push` or PAC CLI regeneration                          |
| Validator files changed         | After edits to `src/generated/validators/*.ts`                         |
| Integration test failures       | After `npm test` shows failing SharePoint CRUD or error-handling tests |
| Before production deployment    | As a pre-deployment quality gate                                       |
| Schema model changed            | After edits to `src/generated/models/*.ts`                             |

---

## 🧩 Agent Pipeline

### Step 1: Analyze SharePoint Configuration

**Agent**: `@power-platform-expert`

**Input**:
- `power.config.json` — connection references, data sources, table GUIDs
- `src/generated/services/` — all generated MainDB_* services
- `src/generated/validators/` — all Zod validator schemas
- `src/generated/models/` — all TypeScript model interfaces
- `src/services/` — site-aware and submission service wrappers
- `src/hooks/use-sharepoint-config.ts` — SharePoint config hook
- `src/hooks/use-main-dbit-by-site.ts` — site-aware hooks
- `src/services/main-dbit-site-service.ts` — site routing service
- `src/services/sharepoint-submission-service.ts` — shared submission types
- `audit/sharepoint-verification/` — any existing verification reports

**Validation Checklist**:

1. **Connection References** — Every data source in `power.config.json` has a matching service in `generated/services/`
2. **Table GUIDs** — Each `tableName` GUID in `power.config.json` resolves to a SharePoint list
3. **Service–Validator Pairing** — Every generated service has a corresponding validator with the same field set
4. **Site Data Source Mapping** — `SITE_DATA_SOURCE` in `main-dbit-site-service.ts` covers all site codes: `MY-PR` (Prai) and `MY-JH` (Johor)
5. **Model–Schema Alignment** — Generated model fields match Zod validator schema fields

**Output**: A report at `docs/sharepoint-validation-report.md` with:
- ✅/❌ status for each validation check
- Missing services, validators, or model fields
- Mismatched column types between model and validator
- Data source completeness per department

---

### Step 2: Document Findings as Spec

**Agent**: `@specification`

**Input**: The report from Step 1 (`docs/sharepoint-validation-report.md`)

**Action**: Generate a structured specification document at `docs/sharepoint-validation-spec.md` containing:

1. **CRUD Validation Requirements** — For each MainDB_* list:
   - CREATE: All required fields present, type-correct payloads
   - READ: Retrieve by ID, retrieve multiple with filters
   - UPDATE: All updatable fields, partial updates
   - DELETE: Delete by ID, cascade behavior
   - Error handling for: network failure, HTTP 429 (throttle), HTTP 409 (conflict), auth failure, 404 (not found)

2. **Data Integrity Requirements**:
   - Required fields are non-nullable at the type level
   - Enums match valid SharePoint choice columns
   - Date fields use ISO 8601 format
   - Person/Group fields have Email + DisplayName + Id

3. **Validator Requirements**:
   - Zod schema covers all model fields
   - Minimum/maximum lengths on string fields
   - Enum validation on choice columns
   - Regex patterns on formatted fields (email, phone, ticket ID)
   - Conditional validation (field A required when field B = value X)

4. **Service Layer Requirements**:
   - Site-aware routing for multi-department lists
   - Proper error propagation (not swallowed)
   - Consistent return types
   - All extension lists paired with correct parent

---

### Step 3: Write Validation Tests (Red Phase)

**Agent**: `@tdd-red`

**Input**: `docs/sharepoint-validation-spec.md`

**Action**: Generate failing integration tests in `src/__tests__/integration/`:

| Test File                               | Coverage                                                                                                      |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `sharepoint-crud.test.ts`               | CREATE/READ/UPDATE/DELETE for MainDB_IT, MainDB_HR, MainDB_QA, MainDB_STR                                     |
| `sharepoint-error-handling.test.ts`     | Network failure, throttling, auth errors, conflict resolution, retry logic                                    |
| `sharepoint-validators.test.ts`         | Zod schema validation — valid payloads pass, invalid payloads fail with correct messages                      |
| `sharepoint-site-routing.test.ts`       | Site-aware routing: MY-PR → maindb_it, MY-JH → maindb_it_jhr fallback, unknown site → error                   |
| `sharepoint-data-integrity.test.ts`     | Required fields enforced, enum values valid, date format enforced, field length constraints                   |
| `sharepoint-extension-lists.test.ts`    | Extension list CRUD when paired with parent record, orphan detection                                          |
| `sharepoint-submission-service.test.ts` | `submit` → writes to MainDB, `submitExtension` → writes to Ext_ list, rollback on failure, notifications sent |

**Pattern**:
```typescript
describe("SharePoint [OPERATION]", () => {
  it("should [EXPECTED BEHAVIOR] when [CONDITION]", async () => {
    // Arrange
    // Act
    // Assert
  });
});
```

Use `@/__mocks__/sharepoint-responses` for mock data and `jest.mock("../../../app-gen-sdk/data")` for connector mocking.

---

### Step 4: Implement Fixes (Green Phase)

**Agent**: `@tdd-green`

**Input**: Failing tests from Step 3 + the validation spec

**Action**: Implement minimal code to make all tests pass:

1. **Missing validators**: Create Zod schemas in `src/generated/validators/` matching each generated service
2. **Schema gaps**: Update `src/generated/models/*.ts` with missing fields or types
3. **Data source fixes**: Update `power.config.json` with correct table GUIDs
4. **Service corrections**: Fix `src/services/*.ts` to match expected behavior
5. **Site routing**: Update `SITE_DATA_SOURCE` mapping and fallback logic
6. **Error handling**: Add retry logic, proper error propagation, and rollback in services

**Enforcement**:
- Run `npx tsc --noEmit` — must pass
- Run `npm test -- --testPathPattern="sharepoint"` — all tests green
- Do NOT over-engineer: minimal changes to make each test pass

---

### Step 5: Refactor & Optimize (Refactor Phase)

**Agent**: `@tdd-refactor`

**Input**: All green tests

**Action**: Clean up, secure, and optimize:

1. **Remove duplication**: Extract common SharePoint mock patterns into `src/__mocks__/sharepoint.ts`
2. **Type safety**: Replace `any` with proper types in service layers
3. **Error messages**: Make error messages actionable and descriptive
4. **Security**: Ensure no credentials or connection strings hardcoded; validate input before sending to SharePoint
5. **Performance**: Batch operations where possible; no N+1 SharePoint queries
6. **Docs**: Update `docs/central-form-reference.md` with any schema corrections found

**Gate**: `npm test` — must still pass. `npx tsc --noEmit` — must still pass.

---

## 🎯 Validation Matrix

| Check                  | What It Validates                                 | Agent                     | Verification       |
| ---------------------- | ------------------------------------------------- | ------------------------- | ------------------ |
| **Schema Alignment**   | Model ↔ Validator ↔ Service ↔ power.config.json   | `@power-platform-expert`  | Manual review      |
| **CRUD Operations**    | Create, Read, Update, Delete for each MainDB list | `@tdd-red` → `@tdd-green` | Automated tests    |
| **Error Handling**     | Network, auth, throttle, conflict, not-found      | `@tdd-red` → `@tdd-green` | Automated tests    |
| **Data Integrity**     | Required fields, enums, formats, constraints      | `@tdd-red` → `@tdd-green` | Automated tests    |
| **Site Routing**       | Multi-site list routing (Prai vs Johor)           | `@tdd-red` → `@tdd-green` | Automated tests    |
| **Extension Lists**    | Parent-child extension list operations            | `@tdd-red` → `@tdd-green` | Automated tests    |
| **Submission Service** | Full submit → extension → notification flow       | `@tdd-red` → `@tdd-green` | Automated tests    |
| **TypeScript Compile** | No type errors                                    | `@tdd-refactor`           | `npx tsc --noEmit` |
| **Code Quality**       | No duplication, secure patterns                   | `@tdd-refactor`           | Code review        |

---

## 🚀 Quick Start

```bash
# Step 1: Run validation analysis
@power-platform-expert validate SharePoint configuration

# Step 2: Generate validation spec
@specification generate spec from docs/sharepoint-validation-report.md

# Step 3: Write failing tests
@tdd-red write tests for SharePoint CRUD validation

# Step 4: Make tests pass
@tdd-green implement minimal fixes for SharePoint tests
npm test -- --testPathPattern="sharepoint"

# Step 5: Refactor
@tdd-refactor clean up SharePoint validation code
npm test
npx tsc --noEmit
```

---

## 📁 Related Files

| Path                                                          | Description                                            |
| ------------------------------------------------------------- | ------------------------------------------------------ |
| `power.config.json`                                           | SharePoint connection references and data source GUIDs |
| `src/generated/services/*.ts`                                 | Generated SharePoint service wrappers (100+ services)  |
| `src/generated/validators/*.ts`                               | Zod validation schemas per service                     |
| `src/generated/models/*.ts`                                   | TypeScript model interfaces                            |
| `src/services/main-dbit-site-service.ts`                      | Site-aware CRUD with Prai/Johor routing                |
| `src/services/sharepoint-submission-service.ts`               | Shared submission types                                |
| `src/hooks/use-sharepoint-config.ts`                          | SharePoint configuration hook                          |
| `src/hooks/use-main-dbit-by-site.ts`                          | Site-aware data hook                                   |
| `src/__tests__/integration/sharepoint-crud.test.ts`           | Existing CRUD integration tests                        |
| `src/__tests__/integration/sharepoint-error-handling.test.ts` | Existing error handling tests                          |
| `src/__mocks__/`                                              | Mock data and connector mocks                          |
| `audit/sharepoint-verification/`                              | Existing verification artifacts                        |

---

## ✅ Definition of Done

- [ ] `docs/sharepoint-validation-report.md` exists with ✅/❌ per check
- [ ] `docs/sharepoint-validation-spec.md` exists with all requirements
- [ ] All 7 test files in `src/__tests__/integration/` exist and pass
- [ ] `npx tsc --noEmit` exits 0
- [ ] `npm test` passes with no failures
- [ ] All found schema gaps documented and fixed
- [ ] Service layer handles all error scenarios tested
- [ ] `docs/central-form-reference.md` updated with any schema corrections
