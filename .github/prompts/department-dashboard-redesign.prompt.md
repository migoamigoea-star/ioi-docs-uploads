---
name: department-dashboard-redesign
description: 'Department-specific home/dashboard redesign: research each department purpose → analyze current dashboard → redesign layout tailored to that department domain. Ensures HR, IT, Production, SHE, Warehouse etc each get a unique dashboard reflecting their domain.'
---

# Department Dashboard Redesign Workflow — End-to-End Execution

**Goal**: Department-specific dashboard live — bespoke layout reflecting the department's unique domain, with relevant KPIs, quick actions, and TDD-verified implementation.

Paste the entire block for the current phase into Copilot Chat. Complete one phase before moving to the next.

---

## Phase 1: Department Purpose Discovery

```
Phase 1 → @domino-migration-agent to research department purpose — discover forms, workflows, KPIs, user personas for {Department Name}
```

Research questions:
1. What is this department's core business function at IOI?
2. What forms does this department use? List form codes with brief purpose each.
3. What data is most critical — what do they track, approve, report on daily?
4. Who are the primary users? (staff requestors, department heads, cross-dept stakeholders, executives)
5. What workflows exist? (approval chains, multi-stage reviews, status transitions)
6. What KPIs or metrics matter most to this department?
7. What cross-department connections exist?

**Hand off**: `docs/department-discovery/{Dept}-purpose-analysis.md`

---

## Phase 2: Current Dashboard Audit

```
Phase 2 → @plan or @hlbpa to audit current dashboard — read src/pages/{dept}/index.tsx, src/pages/{dept}/dashboard.tsx, src/routes/{dept}-routes.tsx, src/pages/dashboard.tsx, identify gaps
```

Audit questions:
1. Does the current page treat this department generically (same layout as others)?
2. Does it show metrics that matter to this department or generic counts?
3. Are quick actions relevant to the department's daily work?
4. Is navigation aligned with how this department organizes its work?
5. What's missing that department users would need at a glance?

**Hand off**: `docs/department-discovery/{Dept}-dashboard-audit.md`

---

## Phase 3: Design the Department-Specific Dashboard

```
Phase 3 → tsx-screen-designer skill to design the dashboard — pick the department personality from the reference table below, then design: hero section, KPI row, quick actions, recent activity, charts, navigation structure
```

**Use the personality table** at the bottom of this file to pick the right dashboard type for the department.

**Layout blueprint**:
1. Hero section — dept name, key metric (big number), status badge
2. KPI row — 3-5 cards with most relevant metrics + dept-appropriate icons
3. Quick actions — 4-6 primary daily actions (distinct per dept)
4. Recent activity — list/table of recent records with status
5. Charts — 1-2 trends relevant to the dept
6. Navigation — how forms are grouped (IT has modules, SHE has categories, etc.)

**Hand off**: Screen design blueprint.

---

## Phase 4: Context Mapping

```
Phase 4 → @context-architect to map implementation files — routes, generated services, form configs, cross-references from other departments
```

**Hand off**: File dependency map.

---

## Phase 5: TDD Red — Write Failing Tests

```
Phase 5 → @tdd-red to write failing tests — dashboard render, metrics display, navigation, error/loading states, cross-site toggle
```

**Hand off**: Test files. Tests fail on run.

---

## Phase 6: TDD Green — Implement

```
Phase 6 → @tdd-green to implement dashboard using develop-tsx-screen skill — follow the design from Phase 3
```

**Hand off**: Working dashboard. All tests pass.

---

## Phase 7: TDD Refactor

```
Phase 7 → @tdd-refactor to apply a11y (WCAG 2.2 AA), performance optimization, code cleanup
```

**Done when**: Production-ready dashboard. All tests pass. Lint clean.

---

## Reference: Dashboard Personality by Department

| Dept | Core Focus | Personality | Key Metrics |
|------|-----------|-------------|--------------|
| IT | Infrastructure, support, SAP | Technical ops center | Open tickets, SLA breaches, server status, access by type |
| HR | Personnel, payroll, training | People operations | Active employees, pending hires, training completions, leave |
| SHE | Safety, health, environment | Safety command center | Open incidents, days since accident, inspection due, risk register |
| PRD | Manufacturing, quality, downtime | Factory floor | Daily output, OEE, downtime hours, defect rate |
| QA/QC | Quality control, lab testing | Lab quality center | Samples pending, tests overdue, NC rates, calibration due |
| STR | Inventory, stock, logistics | Logistics hub | Stock alerts, pending deliveries, inventory turns |
| FIN | Finance, payments, budget | Financial control | Pending invoices, budget variance, claims |
| LOG | Logistics, shipping, receiving | Shipping operations | Pending shipments, overdue receivals |
| R&D | Research, trials | Innovation pipeline | Active projects, trial stage, formulations pending |
| MTN | Maintenance, repairs, equipment | Maintenance control | Open work orders, downtime, PM overdue, spares |
| MKT | Marketing, campaigns | Campaign operations | Active campaigns, material requests, budget spent |
| SEC | Security, access control | Security operations | Incidents, patrol compliance, access badges |
| E&I | Electrical & instrumentation | E&I operations | Calibration due, repair backlog, PM schedule |
| ENG | Engineering, projects, drawings | Engineering projects | Active projects, drawing revisions, permits |
| T&D | Training & development | Learning operations | Upcoming courses, attendance, certs expiring |
| POM | Palm oil mill operations | Mill production | Daily FFB, OER %, quality tests pending |

## Output Files

| Artifact | Location |
|----------|----------|
| Dept purpose analysis | `docs/department-discovery/{Dept}-purpose-analysis.md` |
| Dashboard audit | `docs/department-discovery/{Dept}-dashboard-audit.md` |
| Dashboard page | `src/pages/{dept}/index.tsx` |
| Dashboard tests | `src/pages/{dept}/__tests__/index.test.tsx` |
| Form config | `src/lib/{dept}-forms-config.ts` |
| Routes | `src/routes/{dept}-routes.tsx` |
