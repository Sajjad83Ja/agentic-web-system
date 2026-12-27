# CLAUDE.md
Read AGENTS.md first — it is the contract. This file only adds Claude Code specifics.

- Entry point: /build-site <short topic + description>. The orchestrator agent runs the
  8-stage/6-gate workflow from AGENTS.md in a SEPARATE target repository.
- Agents: .claude/agents/ (orchestrator + 17 specialists + gated 3d-specialist extra).
  Skills are preloaded per agent via frontmatter `skills:`; specialists have no Skill tool,
  so isolation is enforced, not just suggested. UI skills never enter backend context.
- Agent Teams: enabled in .claude/settings.json. Use a real team only in stage 5 build
  (max 2 teammates, SendMessage, shared task board, disjoint ownership). Sequential
  subagents elsewhere. If teams fail, fall back to subagents and record it honestly.
- Hooks enforce: sensitive-path protection, dangerous-command block, session summary,
  subagent log + dashboard re-render. Do not bypass them.
- MCP (.mcp.json.example): Playwright isolated/headless (research + QA screenshots),
  Context7 (library docs), Blender optional/gated. Unsafe browser tools are denied.
- Permission mode: Bypass is acceptable for this project to avoid prompt stalls, but
  destructive, secret, billing, sharing and deploy actions still need explicit approval.
- One simple shell command per Bash call for git/gh setup; never chain with && or ;.
  If a command is blocked, stop and ask the human to approve that exact command.
- UI quality is a first-class requirement, 3D is NOT mandatory. Do not add Blender/WebGL
  unless the human explicitly asks or art direction proves it serves the concept. A beautiful,
  distinctive, non-template UI (identity, typography, colour psychology, composition, whitespace,
  real content, purposeful motion) matters more than effects. Generic AI-slop/template look is a defect.
- No special hero is required. Beautiful, clean, coherent UI across the whole site is the goal.
- Design skill load stays minimal: frontend-design is the single design authority. Do not preload
  competing design/animation skills by default; add GSAP/ui-ux-pro-max only for a named need.
