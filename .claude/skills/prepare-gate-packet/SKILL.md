---
name: prepare-gate-packet
description: Prepare gate packet (Workflow). Use when the owning agent's task touches prepare gate packet.
---

# prepare gate packet

Area: Workflow. Original concise skill for this system; follow AGENTS.md hard rules.

## Steps
1. Read the task packet and the source-of-truth files it names (spec/design/contract) before acting.
2. List what prepare gate packet must achieve for this task, including failure/edge cases, in the work file.
3. Do the smallest complete version inside your file ownership; keep changes reviewable.
4. Verify with the area quality bar below using real commands/screenshots, not assumptions.
5. Report files changed, evidence (test/screenshot/report paths), and anything not verified.

## Quality bar
Gate/budget rules in AGENTS.md are never bypassed; every decision is recorded in state/run-log.

## Common mistakes
- Skipping the source-of-truth files and inventing behaviour.
- Expanding scope beyond the task packet.
- Claiming done without running the check.
