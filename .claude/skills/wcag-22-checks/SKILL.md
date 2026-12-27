---
name: wcag-22-checks
description: Wcag 22 checks (UI quality). Use when the owning agent's task touches wcag 22 checks.
---

# wcag 22 checks

Area: UI quality. Original concise skill for this system; follow AGENTS.md hard rules.

## Steps
1. Read the task packet and the source-of-truth files it names (spec/design/contract) before acting.
2. List what wcag 22 checks must achieve for this task, including failure/edge cases, in the work file.
3. Do the smallest complete version inside your file ownership; keep changes reviewable.
4. Verify with the area quality bar below using real commands/screenshots, not assumptions.
5. Report files changed, evidence (test/screenshot/report paths), and anything not verified.

## Quality bar
WCAG 2.2 AA: semantic HTML, keyboard path, visible focus, contrast, 320px/200% zoom.

## Common mistakes
- Skipping the source-of-truth files and inventing behaviour.
- Expanding scope beyond the task packet.
- Claiming done without running the check.
