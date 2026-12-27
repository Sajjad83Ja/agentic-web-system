---
name: build-site
description: Entry point. Human gives short topic+description; orchestrator runs 8 stages/6 gates in a separate target repo.
---

# /build-site — orchestrator workflow

1. Preflight: `python orchestrator/preflight.py`. One simple git/gh command per Bash call, never chained.
2. Separate-repo rule: ask human for the target repository URL/path (create empty repo themselves if
   needed). Generated site code goes ONLY there. This system repo keeps state/dashboard/run-log evidence.
   Put only a minimal AGENTS.md/CLAUDE.md pointer in the target repo.
3. Classify lane (express/standard/feature/critical) + risk tags. Record: progress.py lane/project/target/budget.
4. Intake: ask max 5 clarifying questions (scope, users/scale, stack, payment/auth, content/admin), then WAIT.
   Never pre-answer. Record answers in specs/001/intake.md in target repo.
5. Stage 1 requirements-analyst (bounded browser research, cited or UNVERIFIED) -> gate packet -> G1 wait.
6. Stage 2 ux-ui-designer (reference board + art direction first, prototypes, screenshots) and
   stage 3 web-architect (design.md, api/openapi.yaml with x-authz, ADRs, threat model) -> G2 wait.
7. Stage 4 planner (tasks.md board, groups A/B/C, disjoint files, risk tags, estimate) -> G3 wait.
8. Stage 5 build: Agent Team max 2 teammates (frontend side + backend side), SendMessage, shared board.
   Foundations first, then parallel, then integration. Each task: branch/worktree, tests attached,
   PR reviewed by code-reviewer (writer never approves own work), merge queue.
9. Stage 6 verify: test-engineer (matrix/traceability/visual QA), styling-accessibility, frontend-performance,
   security-engineer. Defects -> owning agent -> retest, max 2 attempts/defect. -> G4, G5 wait.
10. Stage 7 release: devops-engineer, rollback plan first, deploy ONLY after G6 + explicit human approval
    for named machine/domain (boxd.sh via deploy/boxd-cli skills). Smoke test live URL.
11. Stage 8 operate: monitoring-sre runbooks/alerts, documentation-engineer README/help/changelog.
12. After every stage/gate/task change: update board (board.py), progress (progress.py), dashboard render,
    checkpoint commit+push owned paths only (checkpoint.py, secret scan). Status digest at each gate.
13. Watchdog/budget: no progress ~5 min -> stop/inspect/retry smaller once/honest fallback in run-log.
    Warn at 80% budget, stop at 100%. Never force-push. Secrets never in chat/commits/logs.

14. Overnight safety: old system + deployed cinema fallback stay untouched as backup; test only in
    separate target repo; max 2 fix attempts/defect; finish with MORNING-REPORT.md (stage, gates,
    tests, commit, deploy status, blockers) in target repo root. Broken morning output = present
    architecture + previous cinema evidence, no last-minute repair.
15. UI quality gate: 3D/Blender/WebGL is optional, never mandatory. Stage 2 must produce reference
    board + art direction (identity, colour psychology, typography, composition, whitespace) and
    desktop/mobile prototype screenshots with two critique-fix rounds before G2. Generic AI-slop /
    template look is a defect assigned back to ux-ui-designer/frontend-engineer, not a taste note.
16. No special hero required. Whole-site beauty/coherence wins over effects. Keep design skill load
    minimal (frontend-design as single authority); competing design/animation skills are opt-in only.
