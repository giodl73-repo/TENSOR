# Graduate planning · Lessons 1101–2000

Start at standalone TENSOR `14e322535c06ef0ebbb0c04cb4d6715706c8732d`
on 2027-01-01 UTC. The [previous release](../2027-01-01-volume-xi/WAVE.md)
ends at 1100. [PR 3](https://github.com/giodl73-repo/TENSOR/pull/3)
merged after [the successful run](https://github.com/giodl73-repo/TENSOR/actions/runs/53166871369).
The [main build](https://github.com/giodl73-repo/TENSOR/actions/runs/53167128846)
deployed the same tree. Both public ZIPs matched their digests. The Level 21
upgrade, all 24 trials and the offline final workshop passed.

## Active pulse

[01 · Map graduate study](pulses/01-map.md) asks whether a learner can decide
which data determine an object, construct a proof and defend a comparison
on a case chosen by somebody else. For a first test, compare the identity
with a shear. For the final defense require a prediction, a failure and
a reproducible argument with a named scope.

Read [AGENTS](../../../AGENTS.md), [context](../../../CONTEXT.md),
[plan](../../../PRODUCT_PLAN.md), [roles](../../../.roles/ROLE.md),
[rubric](../../../lesson-rubric.md), [delivery](../../../PROJECT_INTEGRATION.md),
[verification](../../../docs/vtrace/README.md) and [license](../../../LICENSE.md).
This wave proposes an order for writing, testing and teaching the course.
It publishes no lesson, changes no save and assigns no new FOLIO identity.

Keep every future lesson outside the reviewed curriculum until its page,
worked example, accessible activity, assessment and review clear the existing
[admission process](../../../lesson-production.md). A color can span several
levels and cross a book boundary. A level ends when a student can defend
a new result.

## Local checkpoint

The [map and belt proposal](../../../docs/proposals/graduate/README.md)
and [printed record](../../../output/pdf/graduate-roadmap.pdf) are ready
for review. See the [pulse](pulses/01-map.md) for the exact artifacts,
negative controls, 36-level browser rehearsal, Lean 4.34.1 example and
pinned reading checks. The full and short routes preserve the intended
balance as investigations grow from 10 to 40 per volume.

Run from the TENSOR root on the local planning branch.

```powershell
git fetch origin main
git rev-parse HEAD origin/main
py -3.12 -X utf8 check_repository.py --site .local/graduate-plan/testsite
py -3.12 -X utf8 check_repository.py
E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
git diff --check
git diff --cached --check
```

The fresh remote and input revision agreed. The site build verified
1,100 worked examples and published lesson records, 24 levels, 72
SkillPaks and 110 detours. Compared the SHA-256 digest of every file by
relative path to `.local/volume-xi/clean_course-site`. All 1,268 matched.
The student ZIP still has 1,251 files and 6,018,276 bytes with SHA-256
`2ab5e93703d7068d9c97b5aec1d41c2c14ee2c99d24dd4f98f5f6c44761423b5`.
The first staged whitespace check found ten lines introduced by template
indentation. Corrected the generator and repeated both checks.

Keep the proposal local. The next teaching decision is whether a student
can go from a trace collision to a proof about equivariant sections in
two units. Live play, existing saves and the full publication stay at
the previous release pending real lessons and a separate release decision.

The repository check passed with 878 local documentation and seminar links,
1,234 study pages, 22,107 local links, 1,100 concept pages and all 1,100
examples. CHARTER returned zero findings. The worktree and staged whitespace
checks both passed. The guide's SHA-256 is
`2e07c2f812fdabb4a7733f94d64d359ceeae355ada256f331f23397759751ebc`.
