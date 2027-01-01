# TENSOR context

A reader starts with a curve over a small field, predicts a modular coefficient
and uses the same information to compute new point counts. Across ten books the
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

The course has 100 ten-lesson units and eight shorter paths. Ordered curriculum
links, filenames and concept IDs determine navigation and reading identities.
Each lesson has a reviewed text hash in `lesson-scores.json`. Browser progress
is local to an origin. FOLIO tracks reading routes separately. Preserve the
seven handouts, including their original RADIX credits.

Keep mathematical hypotheses visible. A source inspection, a finite computation,
a formal proof check and an observed classroom outcome answer different questions.
The [seminar proposal](docs/proposals/grand-unified-seminar.html) has no assigned
course slots and does not enter the student package.

Run `python -X utf8 check_repository.py` and `git diff --check` before a
checkpoint, plus the affected browser and export checks.
