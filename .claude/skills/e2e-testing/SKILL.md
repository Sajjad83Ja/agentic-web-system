---
name: e2e-testing
description: Requirements-derived test matrix, automated tests and Playwright E2E with defect reporting.
---

# E2E testing
- Build the matrix from acceptance criteria: each criterion -> at least one test.
- Layers: API/unit tests, concurrency invariant tests, Playwright user journeys
  (happy path + key failures), responsive + RTL screenshots.
- Visual checks: inspect desktop/mobile screenshots for a non-blank and
  correctly framed hero/3D canvas, working poster fallback, no clipped or
  overlapping text, readable contrast, correct RTL alignment, and animation
  that does not block primary actions. A correct DOM/API result does not by
  itself pass visual QA.
- Playwright MCP: isolated profile, pinned version, no unsafe tools.
- Defects as tasks with severity/steps/owner; retest after fix; cap 2 attempts.
