# Agentic Web Development System v3

Public repository: `agentic-web-system` (system/control repo). Generated websites live in separate repositories.

A reusable multi-agent system that builds websites from a short prompt, following the
8-stage / 6-gate workflow with an orchestrator and 17 specialist agents.

## What is inside
- `.claude/agents/` — orchestrator + requirements, UX, architect, planner, frontend,
  styling/accessibility, performance, API, database, auth, integrations, test, reviewer,
  security, devops, monitoring/SRE, documentation (+ gated 3d-specialist extra).
- `.claude/skills/` — skill library (workflow, requirements, UX, architecture, planning,
  frontend, UI quality, performance, API, data, auth, integrations, testing, review,
  security, delivery, operations, docs) + imported design skills (frontend-design is the
  design authority; ui-ux-pro-max bounded options only; GSAP motion) + git-workflow,
  deploy, boxd-cli.
- `orchestrator/` — deterministic controller (stdlib Python): progress/dashboard,
  task board, gate packets/approvals, preflight, validate, checkpoint (secret scan +
  stage commit/push), run log, state.
- `templates/` — spec, design, tasks, ADR, threat model, UX flow, OpenAPI, test matrix,
  gate packet, PR, release notes, runbook, status digest, permission matrix, defect.
- `dashboard.html` — graphical progress: overall ring, per-stage bars, gates G1-G6,
  task counts, budget, branch@commit. Offline, auto-refresh.

## Two-repository rule
This repo = the system. Each generated website = its own separate repository.
The orchestrator asks for/creates the target repo, works there, and mirrors
state/dashboard evidence here for presentation.

## Quick start
See START-HERE-FA.md (Persian, step by step). Short version: extract, git init,
create empty GitHub repo for the system, open in Claude Code, Bypass permissions,
then give the short /build-site prompt for the test project in its own repo.

## Checks
    python orchestrator/validate.py
    python -m unittest discover tests
    python orchestrator/progress.py preview   # sample dashboard
