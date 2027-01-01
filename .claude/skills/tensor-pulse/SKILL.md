---
name: tensor-pulse
description: Carry out a TENSOR pulse and record its exact verification evidence.
allowed-tools:
  - Read
  - Write
  - Glob
  - Grep
  - Bash
---

# TENSOR pulse

1. Read `AGENTS.md`, `CONTEXT.md`, `context/waves/PHASES.md`, the active
   wave and the target pulse. Check the branch and record the input revision.
2. Reproduce the teaching or delivery problem. Implement one complete
   change while preserving existing paths and reading identities.
3. For lesson edits apply all eight dimensions of `lesson-rubric.md` and
   review the actual page before refreshing its scorecard. Address findings
   from the six teaching roles.
4. Run `python -X utf8 check_repository.py`, `git diff --check` and the
   additional checks selected in `docs/vtrace/README.md`. Check the staged
   diff as well. Include a clean reader or ZIP check for delivery changes.
5. Update the pulse and wave with the commands, observed results, limits
   and next decision. Keep source checks distinct from proof verification.
