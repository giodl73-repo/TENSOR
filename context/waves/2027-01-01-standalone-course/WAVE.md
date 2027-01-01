# Standalone course

## Goal

A returning reader can start from a clean TENSOR checkout, recover every
lesson and reading ID and share the course without a RADIX installation.
An instructor can try a new synthesis problem without changing the ten books.

Read [AGENTS](../../../AGENTS.md), [context](../../../CONTEXT.md),
[README](../../../README.md) and the [product plan](../../../PRODUCT_PLAN.md).
Use the [teaching panel](../../../.roles/ROLE.md), [verification map](../../../docs/vtrace/README.md),
[reader contract](../../../PROJECT_INTEGRATION.md) and [acceptance record](../../../ACCEPTANCE.md).

## Inputs and decisions

The course tree at RADIX `f6d5acd260e98b952975c12adfe4a59ffe185742` equals
TENSOR `efb031c8a99f700fcba40beb0551a598a5cba51e` at import. See the [eight checkpoints](../../../docs/course-history.md).
Use the CHARTER setup contract at `fde6a330c0ea7bb57b070b1046087ed0fa24ed22`
and the portfolio scaffold reviewed at `3b280c9aa7601ad968b5dbcb86b39f5807e3e6a3`.
The maintainer selected public distribution of all 1,000 lessons.

| Pulse | Outcome | Status |
| --- | --- | --- |
| [01 · Independent checkout](pulses/pulse-01.md) | Rebuild a licensed offline edition with the original reviewed material. | Local package passed |
| [02 · Browser and reader](pulses/pulse-02.md) | Follow paths and retain reading identities and source references. | Local and staged checks passed |
| [03 · Grand Unified Seminar](pulses/pulse-03.md) | Try the missing comparison before deciding whether to write another unit. | Preview checked, teaching trial open |
| [04 · Public delivery](pulses/pulse-04.md) | Verify a fresh public clone, browser and download. | Public clone and updated deployment passed |
| [05 · Finding a lesson](pulses/pulse-05.md) | Check 14 visible lesson and concept searches with CHARTER. | Replay and negative controls passed |
| [06 · SkillPaks](pulses/pulse-06.md) | Navigate 60 SkillPaks by level, with four levels per belt. | Hosted playthrough passed, teaching trial open |

## Boundaries

Keep the RADIX snapshot and all source rights. Use only the TENSOR course
files for the public site. A staged FOLIO catalog stays local. No change to
stored progress, a mounted library, a proof status or a student outcome
follows from this move. Use `python -X utf8 check_repository.py`,
`git diff --check` and the pulse-specific checks before a checkpoint.
