---
name: awesome-automation
description: 'Quick reference for awesome-copilot GitHub Agentic Workflows. These run automatically — no chat invocation needed. Only actionable via `gh aw` CLI or GitHub UI.'
---

# Awesome-Copilot Automated Workflows

These are **GitHub Agentic Workflows** (not chat agents). They run on schedules, slash commands, or manual dispatch. You interact with them via the `gh aw` CLI or GitHub.com UI.

## Available Workflows

| Workflow | Trigger | What It Does |
|----------|---------|--------------|
| `awesome-daily-issues-report` | Daily (weekdays) | Posts a summary of new/open/stale issues as a GitHub issue |
| `awesome-relevance-check` | Comment `/relevance-check` on any issue/PR | Evaluates if the issue/PR is still relevant |
| `awesome-relevance-summary` | Manual `workflow_dispatch` | Summarizes all relevance-check results into one issue |
| `awesome-weekly-comment-sync` | Weekly schedule | Scans for stale code comments, opens draft PR to fix them |

## How to Activate

```bash
# Install gh aw extension
gh extension install github/gh-aw

# Compile workflow .md → .lock.yml
gh aw compile

# Run manually
gh aw run awesome-daily-issues-report
gh aw run awesome-relevance-summary
```

## When to Use Each

- **Daily Issues Report**: Keep team aware of stale issues during migration
- **Relevance Check**: Before closing old migration tickets — check if still needed
- **Comment Sync**: After refactoring TSX screens — catch stale JSDoc/comments
