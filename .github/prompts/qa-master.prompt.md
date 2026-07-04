---
name: qa-master
description: 'Full quality assurance pass: architecture review → adversarial review → quality audit → verification. Uses @hlbpa, @critical-thinking, @devils-advocate, @quality-playbook, @doublecheck.'
---

# QA Master Prompt — End-to-End Execution

**Goal**: All code changes verified and signed off — architecture reviewed, assumptions challenged, edge cases surfaced, quality audited, and verified by independent checks.

Paste the entire block for the current phase into Copilot Chat. Complete one phase before moving to the next.

---

## Phase 1: Architecture Review

```
Phase 1 → @hlbpa to review high-level architecture — module boundaries, data flow, integration points, documentation completeness, ADRs
```

**Done when**: Architecture review report created with any risks flagged.

---

## Phase 2: Critical Thinking

```
Phase 2 → @critical-thinking to challenge assumptions — are we solving the right problem, what alternatives were dismissed, what's the simplest approach
```

**Done when**: Assumptions documented and validated.

---

## Phase 3: Adversarial Review

```
Phase 3 → @devils-advocate to find flaws and edge cases — what happens when data is missing, race conditions, downstream service failures
```

**Done when**: Edge cases cataloged with mitigations.

---

## Phase 4: Quality Engineering Audit

```
Phase 4 → @quality-playbook for 6-phase structured audit — Explore → Generate → Review → Audit → Reconcile → Verify
```

**Done when**: Audit report with findings and fix recommendations.

---

## Phase 5: Verification (Double-Check)

```
Phase 5 → @doublecheck for 3-layer pipeline audit — self-audit of all changes, source verification, adversarial review
```

**Done when**: Verification report with source links for human review.

---

## Phase 6: Principal Sign-Off

```
Phase 6 → @principal-software-engineer for final sign-off — engineering excellence check, pragmatic implementation review, tech debt assessment
```

**Done when**: Sign-off report with any remaining tech debt acknowledged.
