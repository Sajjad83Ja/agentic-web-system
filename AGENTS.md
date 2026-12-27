# AGENTS.md — read first (every agent, every session)

This repo is the CONTROL system: an orchestrator + 17 specialist agents that build
websites through 8 stages and 6 human gates. The generated website lives in a
SEPARATE target repository. Never put generated site code in this repo, and never
copy this system into the target repo (only a minimal AGENTS.md/CLAUDE.md pointer).

## The 8 stages and 6 gates
1 Requirements (requirements-analyst -> specs/NNN/spec.md) — G1
2 UX design (ux-ui-designer -> docs/ux/, prototypes/) — G2 (with 3)
3 Architecture (web-architect -> specs/NNN/design.md, api/openapi.yaml, ADRs) — G2
4 Planning (planner -> specs/NNN/tasks.md) — G3
5 Build (frontend/styling/performance/api/database/auth/integrations; PRs, code-reviewer approves)
6 Verify (test-engineer, code-reviewer, security-engineer, performance, accessibility) — G4, G5
7 Release (devops-engineer) — G6
8 Operate (monitoring-sre, documentation-engineer)

## Three rules
1. Every stage writes a file in the repo. Work passes through files, not chat.
2. Contract first: api/openapi.yaml + shared schemas before frontend/backend code.
3. Writers never approve their own work.

## Lanes (orchestrator classifies)
- express: <=3 files, CSS/content only, no logic/auth/data -> stages 5+6-lite, PR review only.
- standard: small change, existing patterns -> 1,4,5,6; gates G1,G3,G4.
- feature: new page/endpoint/data -> all 8 stages, gates G1-G6.
- critical: touches auth/payments/permissions/PII/migrations/infra or keywords
  login/password/payment/refund/permission/role -> all stages + human review on every PR + G5 mandatory.
When unsure, choose the heavier lane.

## Hard rules
- Short prompt contract: human gives topic + short description only (e.g. /build-site ...).
  The system asks its own clarifying questions (max 5, then waits). Never pre-answer them.
- Max 2 agents active at once (provider constraint). Parallel tasks: disjoint files,
  separate branches/worktrees, merge queue, code-reviewer approval before merge.
- Only the orchestrator runs git/gh. Checkpoint commit+push after every stage. Never force-push.
- Secrets never in chat, commits, logs or dashboard. .env* and keys are hook-blocked.
- Deploy only after G6 + explicit human approval for the named machine/domain.
  Destroy/billing/sharing/API-key actions need separate explicit approval.
- Context: design for 200K, agents work ~120-150K. Small task packet in, summary+files out.
  Internal English; Persian only in user-facing site text; do not read Persian files back.
- Watchdog: blocked/no progress ~5 min -> stop, inspect partial files, retry once smaller,
  else record honest fallback in run-log. Budget: warn 80%, stop 100%.
- Deterministic work (state, board, gates, dashboard, secret scan, validation) is done by
  orchestrator/*.py scripts and hooks, not by model memory.
- Dashboard: python orchestrator/progress.py render -> dashboard.html (overall %, per-stage %,
  gates, tasks, budget, branch@commit). Update it at every stage/gate/task change.

## Overnight safety (non-negotiable)
- Preserve the old system and the deployed cinema fallback untouched as backup. Never
  overwrite, redeploy or "fix" them during an overnight test run.
- Overnight test work happens ONLY in the separate target repository.
- Max 2 fix attempts per defect; then record blocker and move on / escalate in report.
- Every overnight run must end with MORNING-REPORT.md in the target repo root:
  stage reached, gates G1-G6 status, tests run + results, last commit hash + branch,
  deploy status (deployed URL or explicitly not deployed), blockers, next step.
- Morning triage: if overnight output is broken, do NOT attempt last-minute repair
  before the presentation. Present the new architecture + previous cinema site as
  evidence of the earlier system, and state the overnight result honestly.
