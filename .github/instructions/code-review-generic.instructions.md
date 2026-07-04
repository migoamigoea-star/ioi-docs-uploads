---
applyTo: "**"
description: "Comprehensive code review guidelines covering architecture, security, performance, readability, testing, and project-specific checks for IOI Group M365 migration, Power Apps, TypeScript/React, SharePoint, and Power Automate code reviews."
---

# Code Review — Generic Instructions

Comprehensive code review rules for all project artifacts. Every review dimension includes severity classification, detection approach, and actionable acceptance criteria.

**Severity levels:**

- **CRITICAL** — Must be fixed before merge. Causes incorrect behavior, security vulnerability, data loss, or production outage.
- **IMPORTANT** — Significant concern. Fix before next release or in the same sprint.
- **SUGGESTION** — Improvement opportunity. Address in a future iteration or when related changes are made.

---

## Code Review Principles

1. **Review intent, not just implementation.** Ask whether the code solves the right problem in the right way before checking syntax.
2. **Be specific and actionable.** Every comment must state exactly what is wrong and, unless trivial, suggest how to fix it.
3. **Separate signal from noise.** Distinguish blockers from style preferences. Do not block merges over formatting or naming conventions unless they violate project standards.
4. **Review what the author wrote, not what you would have written.** Accept valid alternative approaches that meet the project's quality bar.
5. **Verify evidence before requesting changes.** Do not assume field names, column types, API contracts, or business rules. Check source evidence (SharePoint schema, DXL source, form config, generated services).
6. **Automate what can be automated.** Suggest lint rules, type checks, or CI gates instead of repeating manual review comments.

---

## Severity Classification

| Label          | Definition                                                                                                                    | Action                                       |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| **CRITICAL**   | Bug, vulnerability, data loss, or broken contract. Will cause production failure.                                             | Block merge. Fix immediately.                |
| **IMPORTANT**  | Performance regression, maintainability issue, missing error handling, incomplete edge case. Will cause pain in next release. | Fix in same sprint or next release.          |
| **SUGGESTION** | Readability, consistency, minor optimisation, future-proofing. Nice-to-have.                                                  | Plan for backlog or batch with related work. |

---

## Review Dimensions

### Dimension 1: Correctness & Logic

- **Severity default**: CRITICAL
- **Detection**: Trace all code paths — happy path, error path, edge cases, empty states.

| Check                                 | Detection                                                                           | Acceptable                                             |
| ------------------------------------- | ----------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Business logic matches requirements   | Diff against spec, user story, or evidence                                          | All requirements implemented correctly                 |
| No silent failures                    | Search for empty `catch {}`, swallowed errors, unhandled promises                   | Every failure is logged, reported, or surfaced to user |
| No off-by-one or boundary errors      | Check loops, pagination, date ranges, array indices                                 | All boundaries tested                                  |
| No dead code or unreachable paths     | Search for unreachable `return`, if-else that always takes one branch               | Removed or documented with a reason                    |
| Form field mapping is correct         | Verify against `mapping/field-mapping.csv`, SharePoint schema, or `submitTransform` | Every field maps to the correct column                 |
| Workflow/status transitions are valid | Trace all status values against workflow definition                                 | Every transition is authorised and documented          |

### Dimension 2: Security

- **Severity default**: CRITICAL
- **Detection**: Use `security-and-owasp.instructions.md` as reference. Check OWASP Top 10 2025 categories.

| Check                                              | Detection                                                                           | Acceptable                                          |
| -------------------------------------------------- | ----------------------------------------------------------------------------------- | --------------------------------------------------- |
| No secrets in code                                 | Grep for hardcoded API keys, passwords, tokens, connection strings                  | All secrets in environment variables or Key Vault   |
| Input is validated                                 | Check all user-facing inputs (form fields, query params, API bodies)                | Server-side validation with zod/joi/class-validator |
| SQL/NoSQL injection prevented                      | Check for string concatenation in queries                                           | Parameterised queries or ORM only                   |
| XSS prevented                                      | Check `dangerouslySetInnerHTML`, `v-html`, `[innerHTML]`, `bypassSecurityTrustHtml` | DOMPurify or text-only interpolation                |
| Authentication and authorisation on every endpoint | Check route definitions                                                             | Auth middleware on all protected routes             |
| JWT/API tokens handled securely                    | Check token storage, expiration, algorithm enforcement                              | httpOnly cookies, short expiry, enforced RS256      |
| Safe file operations                               | Check user-controlled file paths                                                    | Path traversal prevention, allowed directories      |
| Safe deserialization                               | Check `JSON.parse`, `eval`, `Function()`                                            | No eval; JSON.parse on trusted data only            |

See `security-and-owasp.instructions.md` for the full security checklist.

### Dimension 3: Performance

- **Severity default**: IMPORTANT
- **Detection**: Use `performance-optimization.instructions.md` as reference. Check Core Web Vitals (LCP, INP, CLS).

| Check                                         | Detection                                            | Acceptable                                                       |
| --------------------------------------------- | ---------------------------------------------------- | ---------------------------------------------------------------- |
| No render-blocking resources                  | Check `<head>` for sync scripts, large CSS           | Async/defer scripts, critical CSS inlined                        |
| Lazy loading applied correctly                | Check `loading="lazy"` placement                     | Above-fold images are eager; below-fold are lazy                 |
| No layout shifts from missing dimensions      | Check `<img>`, `<video>`, `<iframe>`                 | Always have `width` and `height`                                 |
| No client-side data fetching for main content | Check `useEffect` + `fetch` patterns                 | Server Components or Server-Side data fetching                   |
| Bundle size is controlled                     | Check imports — barrel files, large libraries        | Direct imports, tree-shaken, dynamic imports for routes          |
| Re-renders are minimised                      | Check React `key` props, Angular `OnPush`, Vue `key` | Stable keys, memoised callbacks, signals                         |
| No memory leaks                               | Check event listeners, intervals, subscriptions      | All cleaned up in `useEffect` return, `onDestroy`, `onUnmounted` |

See `performance-optimization.instructions.md` for the full performance checklist.

### Dimension 4: Accessibility (a11y)

- **Severity default**: IMPORTANT
- **Detection**: Use `a11y.instructions.md` as reference. Check WCAG 2.2 AA criteria.

| Check                             | Detection                                                                          | Acceptable                                                                             |
| --------------------------------- | ---------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| All inputs have labels            | Check `<input>`, `<select>`, `<textarea>` for associated `<label>`                 | Every input has visible label or `aria-label`                                          |
| Keyboard navigation works         | Check `onClick` on divs/span without keyboard handler                              | Interactive elements are `<button>`, `<a>`, or have `role` + `tabindex` + key handlers |
| Focus indicator visible           | Check `outline: none` or `outline: 0`                                              | Focus-visible outlined with sufficient contrast                                        |
| Alt text on images                | Check `<img>` / `<Image>`                                                          | Informational images have descriptive alt; decorative have `alt=""`                    |
| Colour is not sole differentiator | Check error/success/warning states                                                 | Added icon, pattern, or text indicator                                                 |
| Heading hierarchy                 | Check `h1` → `h2` → `h3` structure                                                 | No gaps, one `h1` per page                                                             |
| ARIA used correctly               | Check `aria-hidden` on focusable elements, redundant `role="button"` on `<button>` | ARIA follows ARIA rules                                                                |

See `a11y.instructions.md` for the full accessibility checklist.

### Dimension 5: Code Quality & Maintainability

- **Severity default**: IMPORTANT
- **Detection**: Readability, structure, duplication, testability.

| Check                           | Detection                                                             | Acceptable                                                |
| ------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------- |
| Meaningful names                | Check variables, functions, classes, components                       | Names describe purpose, not implementation                |
| Single Responsibility           | Check component/function scope                                        | Does one thing and does it well                           |
| No code duplication             | Grep for repeated patterns                                            | Extracted into shared function, hook, or component        |
| Error handling is comprehensive | Check `try/catch`, error boundaries, network failures, null/undefined | Every error path has explicit handling                    |
| No stubs or TODOs               | Grep for `TODO`, `FIXME`, `HACK`, `placeholder`, throw NotImplemented | All code is implemented                                   |
| TypeScript strictness           | Check `any`, `as` casts, `@ts-ignore` / `@ts-expect-error`            | No `any` except verified edge cases; no suppress comments |
| Tests exist for new logic       | Check `*.test.*` or `*.spec.*` files                                  | New behaviour has tests at appropriate pyramid level      |

### Dimension 6: Architecture & Patterns

- **Severity default**: IMPORTANT
- **Detection**: Consistency with project architecture decisions.

| Check                             | Detection                                                          | Acceptable                                                    |
| --------------------------------- | ------------------------------------------------------------------ | ------------------------------------------------------------- |
| Pattern consistency               | Compare to 2-3 similar implementations in codebase                 | Follows established project patterns                          |
| No backward-compatibility layers  | Check for v1/v2, legacy/enhanced, old/new parallel implementations | Direct replacement, not parallel                              |
| Layer separation                  | Check imports across layers                                        | UI does not import DB directly; services talk to repositories |
| Dependency injection              | Check constructor/service usage                                    | Dependencies injected, not instantiated internally            |
| Component tree is well-structured | Check component hierarchy                                          | Container/presentational split; reusable parts extracted      |

### Dimension 7: Testing Quality

- **Severity default**: IMPORTANT
- **Detection**: Use `qa-engineering-best-practices.instructions.md` as reference.

| Check                           | Detection                                                 | Acceptable                                                                  |
| ------------------------------- | --------------------------------------------------------- | --------------------------------------------------------------------------- |
| Tests cover acceptance criteria | Cross-reference test scenarios against requirements       | Every AC has a corresponding test                                           |
| Tests are deterministic         | Check for `sleep`, `Math.random`, `Date.now` without mock | No flaky tests; all state is controlled                                     |
| Mock boundaries are correct     | Check what is mocked vs what is real                      | External boundaries mocked; business logic tested with real implementations |
| Tests are independent           | Check shared state between tests                          | Each test sets up and tears down its own data                               |
| Test names are descriptive      | Check `it('should...')`                                   | Names describe scenario, action, and expected result                        |

### Dimension 8: Documentation & Comments

- **Severity default**: SUGGESTION
- **Detection**: Use `self-explanatory-code-commenting.instructions.md` as reference.

| Check                                   | Detection                                           | Acceptable                                          |
| --------------------------------------- | --------------------------------------------------- | --------------------------------------------------- |
| Public API documented                   | Check exported functions, components, hooks         | JSDoc/TSDoc for non-trivial public APIs             |
| Code explains WHY, not WHAT             | Check comments                                      | Comments explain reasoning, not "increment counter" |
| README/docs updated for feature changes | Check if feature adds/changes user-facing behaviour | README, changelog, and relevant docs updated        |
| Complex logic has inline explanation    | Check regex, algorithms, business rules             | At least a one-line comment explaining intent       |

---

## Project-Specific Checks (IOI Domino → M365 Migration)

### Field and Data Mapping

| Check                                                        | Severity  | Detection                                                                                               |
| ------------------------------------------------------------ | --------- | ------------------------------------------------------------------------------------------------------- |
| Form fields map to real SharePoint columns                   | CRITICAL  | Verify against `docs/central-form-reference.md`, `mapping/field-mapping.csv`, or live SharePoint schema |
| `FormCode` discriminator used for MainDB lists               | CRITICAL  | Every MainDB list query filters by `FormCode`                                                           |
| `submitTransform` correctly maps form fields → model columns | IMPORTANT | Check the config's `submitTransform` function matches actual column internal names                      |
| Choice fields use `.Value` in Power Fx                       | CRITICAL  | Grep for Choice field references without `.Value`                                                       |
| People fields use `Office365Users` or SharePoint Person      | IMPORTANT | No plain-text name/email for people fields                                                              |
| Attachment handling is correct                               | IMPORTANT | Attachment controls wired to SharePoint column; upload + viewer present                                 |

### Workflow & Approval

| Check                                      | Severity  | Detection                                                               |
| ------------------------------------------ | --------- | ----------------------------------------------------------------------- |
| Approval logic matches discovered workflow | CRITICAL  | Verify against source PDF, DXL, or `docs/04_WORKFLOW_APPROVAL_RULES.md` |
| No fabricated approval buttons             | CRITICAL  | Do not add Approve/Reject unless approval is confirmed per form         |
| Status transitions follow defined values   | IMPORTANT | Every status update maps to a valid next status                         |
| Role-based visibility for workflow actions | IMPORTANT | Approval buttons visible only to assigned approver role                 |

### SharePoint & Data Layer

| Check                                    | Severity  | Detection                                                                        |
| ---------------------------------------- | --------- | -------------------------------------------------------------------------------- |
| No hardcoded site URLs                   | IMPORTANT | Site URLs from config or environment, not string literals                        |
| PATCH sends only changed fields          | IMPORTANT | No `PATCH { ...entireItem }` — send only modified columns                        |
| Delegation warnings addressed            | IMPORTANT | Check Filter, LookUp, Search against large lists for delegation-safe expressions |
| Error handling for SharePoint operations | IMPORTANT | Every Patch/Remove/SubmitForm has error handling or `Errors()` check             |

### Power Apps Canvas (.pa.yaml)

| Check                                      | Severity   | Detection                                                                 |
| ------------------------------------------ | ---------- | ------------------------------------------------------------------------- |
| No Children on Button/Label/Icon           | CRITICAL   | `pa-yaml-compliance-auditor` check or manual inspection                   |
| No OnSelect on GroupContainer              | CRITICAL   | OnSelect on GroupContainer is not supported                               |
| No Color on Icon                           | CRITICAL   | Use `Fill` for Icon controls                                              |
| All properties under `Properties`          | CRITICAL   | Properties not in the root of a control definition                        |
| Globally unique control names              | CRITICAL   | No two controls share the same name across screens                        |
| Power Fx sequences are semicolon-delimited | IMPORTANT  | Multi-statement formulas use `;` separator                                |
| Modern controls used where suitable        | SUGGESTION | Prefer modern over classic controls for new screens                       |
| `pa-yaml-reference` schema consulted       | IMPORTANT  | All controls follow Source Code v3.0 schema per `pa-yaml-reference` skill |

Reference: `canvas-pa-yaml.instructions.md`, `msapp-builder.instructions.md`, `pa-yaml-reference` skill.

### Power Automate Flows

| Check                                  | Severity  | Detection                                                        |
| -------------------------------------- | --------- | ---------------------------------------------------------------- |
| Trigger matches intended event         | CRITICAL  | SharePoint trigger on correct list and column                    |
| No premium connectors without approval | CRITICAL  | Standard connectors only unless explicitly approved              |
| Error handling on HTTP/API actions     | IMPORTANT | Configure retry policy or configure run-after for failures       |
| Expression functions are valid         | IMPORTANT | Verify against `azure-logic-apps-power-automate.instructions.md` |
| Deep links to Power Apps are correct   | IMPORTANT | Use standard deep-link pattern (`app.ms/powerapps/...`)          |

### Power Apps Code-First App (TypeScript/React)

| Check                                                 | Severity  | Detection                                                                                             |
| ----------------------------------------------------- | --------- | ----------------------------------------------------------------------------------------------------- |
| Source of truth check                                 | CRITICAL  | Verify `docs/central-form-reference.md` before creating/modifying any form code                       |
| Uses canonical form/list/detail layout                | IMPORTANT | `FormSubmissionLayout`, `DatabaseView` + `DatabaseTable`, `DynamicSubmissionDetails`                  |
| No duplicate pages or components                      | IMPORTANT | Check `src/App.tsx`, department route files, and existing components before creating new              |
| Generated services, models, hooks not manually edited | IMPORTANT | Run `pac code generate` instead of editing generated files                                            |
| Uses existing design tokens                           | IMPORTANT | Colors/spacing from `src/index.css` CSS variables; status from `color-tokens.ts` or `status-utils.ts` |

---

## Review Workflow

### Before-Review Checklist

- [ ] Read the PR description and understand what is being changed and why
- [ ] Read any linked issues, specs, or user stories
- [ ] If applicable, verify against source evidence (SharePoint schema, DXL, form config, evidence files)
- [ ] Check which instruction files apply (a11y, security, performance, pa-yaml, etc.)

### During Review

1. **Start with correctness and security** — the most expensive bugs to fix are production incidents
2. **Move to architecture and patterns** — are these the right abstractions?
3. **Check project-specific rules** — SharePoint, Power Fx, form mapping, workflow
4. **Review performance and accessibility** — Core Web Vitals and WCAG
5. **Check code quality and tests** — readability, duplication, coverage
6. **Documentation and comments** — are they updated?

### Classification Rules

| Finding Count                                 | Verdict            | Action                                                       |
| --------------------------------------------- | ------------------ | ------------------------------------------------------------ |
| 0 CRITICAL, ≤2 IMPORTANT, any SUGGESTION      | **APPROVED**       | Merge after addressing IMPORTANT items                       |
| 1+ CRITICAL                                   | **REJECTED**       | Must fix all CRITICAL items before re-review                 |
| 3+ IMPORTANT                                  | **NEEDS REVISION** | Fix IMPORTANT items before merge                             |
| Pattern violations across multiple dimensions | **REJECTED**       | Architecture review or refactoring required before re-review |

### After-Review Checklist

- [ ] All CRITICAL and IMPORTANT items are addressed or have documented exceptions
- [ ] Reviewer has verified the fix (re-review or approval comment)
- [ ] Evidence-based rules are satisfied (field mapping, form config, workflow contract)
- [ ] Branch is up to date with target branch
- [ ] CI passes (lint, typecheck, build, tests)

---

## Framework-Specific Quick Checks

### TypeScript / React

| Check                           | How                                                                       |
| ------------------------------- | ------------------------------------------------------------------------- |
| `"use client"` only when needed | Push client directive to leaf interactive components                      |
| No `any` types                  | Use explicit types, generics, or branded types                            |
| React hooks rules               | No conditional hooks; deps array complete; no stale closures              |
| Key props on lists              | Stable unique `key` — never array index for dynamic lists                 |
| Event handler performance       | No inline arrow functions in render where they cause cascading re-renders |

### Angular

| Check                                 | How                                                                      |
| ------------------------------------- | ------------------------------------------------------------------------ |
| Signals used for reactive state       | Prefer `signal()` / `computed()` / `input()`; minimize `BehaviorSubject` |
| `OnPush` or zoneless change detection | No default change detection on any component                             |
| `@defer` for below-fold content       | Defer heavy components that are not immediately visible                  |
| `async` pipe or `toSignal`            | No manual subscriptions without cleanup                                  |

### Power Fx

| Check                         | How                                                              |
| ----------------------------- | ---------------------------------------------------------------- |
| `.Value` on Choice columns    | Every `Choices()` reference or Choice comparison uses `.Value`   |
| Patch targets correct list    | Verify list name — not hardcoded, uses variable or context       |
| Delegation-safe queries       | `Filter`, `LookUp`, `Search` use indexed columns for large lists |
| Semicolons between statements | Multi-line formulas have `;` at end of each line except last     |

---

## Anti-Patterns to Flag

### Universal

- **"It works on my machine"** — environment-specific assumptions without verification in CI
- **"We'll fix it later"** — deferring CRITICAL or IMPORTANT items without a documented plan
- **Magic numbers or strings** — hardcoded values without named constants
- **Copy-paste without adaptation** — duplicate code that should be extracted or parameterised
- **Feature flags for old vs new** — direct replacement, not parallel implementations

### IOI Project-Specific

- **Adding approval to a form that doesn't need it** — verify against `docs/04_WORKFLOW_APPROVAL_RULES.md`
- **Overwriting useful documentation** — append, annotate, or diff before replacing
- **Creating duplicate pages** — check route files and existing pages first
- **Storing form data in `remarks` JSON** — use model columns per DEC-2026-007
- **Premium connectors without architecture approval** — verify connector tier
- **Editing generated TypeScript models/services** — run `pac code generate` instead

---

## Reference Documents

| Document                                                 | Purpose                                                  |
| -------------------------------------------------------- | -------------------------------------------------------- |
| `a11y.instructions.md`                                   | WCAG 2.2 AA accessibility standards                      |
| `security-and-owasp.instructions.md`                     | OWASP Top 10 2025 secure coding                          |
| `performance-optimization.instructions.md`               | Core Web Vitals performance standards                    |
| `qa-engineering-best-practices.instructions.md`          | Testing, test pyramid, bug reporting                     |
| `canvas-pa-yaml.instructions.md`                         | Canvas App PA YAML naming, formulas, compliance          |
| `msapp-builder.instructions.md`                          | .msapp build/pack/repair rules                           |
| `pa-yaml-reference` (skill)                              | Source Code v3.0 schema for all controls                 |
| `azure-logic-apps-power-automate.instructions.md`        | Power Automate workflow standards                        |
| `self-explanatory-code-commenting.instructions.md`       | Commenting: explain WHY, not WHAT                        |
| `no-heredoc.instructions.md`                             | No terminal heredoc for file creation                    |
| `domino-migration.instructions.md`                       | Domino → M365 migration rules and form inventory         |
| `ioi-power-platform-modernization-agent.instructions.md` | Agent rules for SharePoint, flows, OneDrive              |
| `docs/central-form-reference.md`                         | Single source of truth for all form definitions          |
| `docs/04_WORKFLOW_APPROVAL_RULES.md`                     | Per-form approval classification                         |
| `docs/repo-knowledge-base.md`                            | Repo folder inventory and governance                     |
| `mapping/field-mapping.csv`                              | Field-by-field Domino → M365 mapping                     |
| `AGENTS.md`                                              | All agents, workflows, instructions, and skills registry |
| `.github/copilot-instructions.md`                        | Project-specific Copilot model selection rules           |

---

## Review Response Format

### For an Approved Review

```
## Code Review — APPROVED

**Files reviewed**: [N]
**Severity**: 0 CRITICAL, [N] IMPORTANT, [N] SUGGESTION

### Important Items to Address (optional)

### Suggestions for Future (optional)
```

### For a Rejected or Needs-Revision Review

```
## Code Review — REJECTED / NEEDS REVISION

**Files reviewed**: [N]
**Severity**: [N] CRITICAL, [N] IMPORTANT, [N] SUGGESTION

### Critical Issues

### Important Issues

### Suggestions

### Verification Required
```
