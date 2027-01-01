# TENSOR context

A reader starts with a curve over a small field, predicts a modular coefficient
and uses the same information to compute new point counts. Across thirteen books the
question stays the same. What information survives a change of description,
and what argument permits the change?

## Ownership

TENSOR owns its [teaching sequence](roadmap.md), browser files, exam sources,
editorial checks and FOLIO exporter. The project moved from RADIX with its
[course history](docs/course-history.md). Run commands from this checkout.
The offline edition has no dependency on a second repository.

- [Start here](README.md) for readers and the first command.
- [Product plan](PRODUCT_PLAN.md) and [waves](context/waves/PHASES.md) for scope.
- [Teaching panel](.roles/ROLE.md), [production](lesson-production.md) and
  [verification map](docs/vtrace/README.md) for changes.
- [Consumer contract](PROJECT_INTEGRATION.md), [acceptance](ACCEPTANCE.md)
  and [source rights](LICENSE.md) for delivery.

## Invariants

The course has 130 ten-lesson units and eleven shorter paths. Ordered curriculum
links, filenames and concept IDs determine navigation and reading identities.
Each lesson has a reviewed text hash in `lesson-scores.json`. Browser progress
is local to an origin. FOLIO tracks reading routes separately. Preserve the
ten handouts and the original RADIX credits on the first seven.

Keep mathematical hypotheses visible. A source inspection, a finite computation,
a formal proof check and an observed classroom outcome answer different questions.
The [Grand Unified Seminar](synthesis-book.html) occupies lessons 1001–1100.
Its [oral guide](docs/proposals/grand-unified-seminar.html) for 1001–1010
and the [optional SkillPaks pilot](docs/skillpaks.md) stay outside the ZIP.
[What traces determine](recovery-book.html) occupies lessons 1101–1200.
[Local fields and reciprocity](reciprocity-book.html) occupies lessons 1201–1300.
The student package includes the written defenses and the three Lean sources.
Keep the original Level 20 Black Belt and all four seminar stripes at
Level 24. The [Red sequence](docs/skillpaks.md#the-four-red-stripes) adds
Levels 25–28 in Volume XII. [Copper I–IV](docs/skillpaks.md#the-first-four-copper-stripes)
add Levels 29–32. The next two Copper stripes and later colors remain a
[proposal](docs/proposals/graduate/README.md). See the active wave for
which editions have reached readers.

Run `python -X utf8 check_repository.py` and `git diff --check` before a
checkpoint, plus the affected browser and export checks.
