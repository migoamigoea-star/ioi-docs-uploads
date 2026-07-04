---
name: screen-build-master
description: 'End-to-end TSX screen development: design → map deps → TDD build → validate SharePoint integration. Combines Workflow 2 + Workflow 3 from AGENTS.md.'
---

# Screen Build Master Prompt — End-to-End Execution

**Goal**: Production-ready React TSX screen — designed, dependency-mapped, test-covered, implemented, and hardened (a11y + performance + security).

Paste the entire block for the current phase into Copilot Chat. Complete one phase before moving to the next.

---

## Phase 1: Screen Design

```
Phase 1 → @expert-react-frontend-engineer to design the React TypeScript screen — component tree, hooks, state shape, route
```

**Input**: Form name, screen type (new/list/detail/approval), reference spec.
**Hand off**: Screen design spec.

---

## Phase 2: Context Mapping

```
Phase 2 → @context-architect to map multi-file dependencies — list all files that need creation/modification (routes, services, types, generated SharePoint services, validators)
```

**Hand off**: File dependency map.

---

## Phase 3: TDD Red — Write Failing Tests

```
Phase 3 → @tdd-red to write failing tests for screen behavior — render, CRUD, validation, error states, empty states
```

**Hand off**: Test files. Tests fail on run.

---

## Phase 4: TDD Green — Implement

```
Phase 4 → @tdd-green to implement minimal code passing all tests
```

**Hand off**: Working implementation. All tests pass.

---

## Phase 5: SharePoint Validation Gate

```
Phase 5 → @power-platform-expert to validate SharePoint integration:
  - power.config.json ↔ generated services ↔ validators ↔ models alignment
  - CRUD operations match SharePoint list schema
  - Error handling for all HTTP status codes
  - Site routing and extension list support
```

**Hand off**: Validation findings report.

---

## Phase 6: Fix Gaps (if needed)

```
Phase 6 → If Phase 5 found issues: @tdd-red for new failing tests → @tdd-green to fix → re-run validation
```

**Done when**: Validation passes with zero issues.

---

## Phase 7: TDD Refactor

```
Phase 7 → @tdd-refactor to clean up — remove duplication, enforce types, fix security, update docs
```

**Done when**: Production-ready screen. All tests pass. Lint clean.
