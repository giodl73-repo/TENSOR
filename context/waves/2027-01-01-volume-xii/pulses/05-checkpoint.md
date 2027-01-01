# 05 · Local checkpoint and search

## Input and revision

The course revision is `bbcf89fa4f6831e53d522eb8a9e46dc98cb6e3b6`,
tree `e9d97401a313b8f7688a685ecfd3e5d9e58fddb4`, on
`codex/volume-xii`. Its parent is the graduate planning revision
`faf067c5b7292c21a90e3fb2d020a2c1842484a8`. Codex checked the
changes on 2027-01-01 UTC in the standalone TENSOR repository.
The public seminar baseline is
`14e322535c06ef0ebbb0c04cb4d6715706c8732d`. No external release
or remote reader update is part of this review.

    py -3.12 -X utf8 check_repository.py
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
    git diff --check
    git diff --cached --check
    git write-tree
    git diff --check faf067c5b7292c21a90e3fb2d020a2c1842484a8 HEAD

These passed. The course checkpoint checked 1,031 project links,
1,346 course pages, 24,336 local course links and 1,200 reviews and
examples. CHARTER reported six role files, all six signal sections
and no findings. The two negative prime inputs and the recovery with
5 and 7 passed. The staged change covered 297 files. The working tree
was clean after committing the course.

## Browser and teaching checks

Follow the [ten-unit checks](02-recovery.md), [SkillPaks](03-skillpaks.md)
and [edition checks](04-edition.md) for the commands, lesson-level limits
and edition digests. The complete browser walk tested ten paths and
counted 1,200 concept cards with scripts both enabled and disabled. It opened the
900 lessons from 301 through 1200 at 360 and 1250 px, followed the concept
link and back, and opened predictions, hints and answers by keyboard.
The experiments exercised 17,546 combinations, including 1,290 in XII.

    node .local/volume-xii/narrow.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" .local/volume-xii/download/TENSOR
    py -3.12 -X utf8 recovery_handout.py --fonts C:/Windows/Fonts --output .local/volume-xii/defense-repeat.pdf

The local narrow-screen inspection opened the extracted book guide,
short path and 100 new lessons with every disclosure expanded. It tested
320 px at normal size and 768 px with the root text size doubled.
No page, heading, caption, answer control or named diagram exceeded the
viewport. Keyboard navigation reached the three warm-ups at 229, 1072
and 1100. The assessment rebuild matched the eight-page handout byte
for byte. Those checks do not replace a learner or accessibility study.

## Search and recovery

CHARTER revision `fde6a330c0ea7bb57b070b1046087ed0fa24ed22`.
The [23-case plan](../../../../docs/search/plan.json) has LF-normalized
SHA-256 `f003c9253b8042f53d573edc10506976b683042feff7d6e7a72cd1977065b32d`.
The [browser adapter](../../../../capture_search.cjs) first refused to
record the uncommitted pages against the old revision. The previous
capture remained intact. After the course checkpoint the two Playwright
1.66.0 installations produced identical observations at 390 px. The
course capture had SHA-256
`525734463614b24a53cb83cde94d9b33f809469b45c5bacca0b490dfe260ffa5`.
The revision is part of the capture, so a documentation commit changes
that digest even if the observed results stay the same.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node capture_search.cjs C:/src/FOLIO $edge
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json
    node capture_search.cjs .local/browser $edge
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json

All 23 cases passed. All 19 ranked results fell within their limits.
Seventeen came first. “Tensor rank” was second and “nonzero calibration”
fourth. The two cofinite cards still had different titles and destinations.
The queries “1201”, “401 500” and “xylophone coefficient” returned zero.
All five new targets came first, including the two concept cards, the
first lesson, the multiplicity lab and the final workshop.

In isolated copies of the output, substitute the first hit from
`lesson-seminar-end` for the first hit from `lesson-recovery`, then test
a second file with its correct destination but the query changed to 1102.

    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xii/wrong-target.json
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xii/wrong-query.json

The first exited 1 with the forbidden workshop at 1100. The second exited
2 with a query mismatch. The original capture passed again. These checks
record results for a specified set of queries. Observe actual users to
learn which terms they try without a prompt.

## Clean source and preserved downloads

    git archive --format=zip --output=.local/volume-xii/clean-xii.zip bbcf89fa4f6831e53d522eb8a9e46dc98cb6e3b6
    py -3.12 -X utf8 -m zipfile -e .local/volume-xii/clean-xii.zip .local/volume-xii/clean-xii
    py -3.12 -X utf8 .local/volume-xii/clean-xii/check_repository.py --site .local/volume-xii/clean-xii-site
    py -3.12 -X utf8 .local/volume-xii/clean-xii/check_formal.py --lean E:/src/tensor/.local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check .local/volume-xii/clean-xii --json
    py -3.12 -X utf8 .local/volume-xii/compare-distribution.py

All five build and review commands and the archive creation passed.
CHARTER found no issues. All 99 declaration reports matched their
expected dependencies and the compiler rejected all three false claims.
The comparison script used the [two earlier editions](04-edition.md#earlier-archives)
and compared the site from the archive with the final working copy
build. The same 1,383 relative paths had identical bytes. It also
recomputed the three ZIP digests, compared them to the two workflow
pins and the current receipt, and tested every compressed entry.
All three matched. The new 1,365-file ZIP has SHA-256
`747ba6c7c97e1c815b884bc597bcb1574f6dd8fe1ec16615e9798a42b4374312`.

The local inspection scripts under `.local` are disposable. To repeat
their comparisons from two clean builds, compare the sorted paths and
SHA-256 for every staged file, verify the three receipts and use
`python -m zipfile -t` on each archive. The checked-in tests and
source files reproduce the course without the authoring directory.

The final documentation-only checkpoint records this run. Repeat the
offline and CHARTER checks, both whitespace checks and the unchanged
browser search plan for that checkpoint. Learner retention, independent
marking, physical Android reading and the treatment of the external
mathematical claims remain open as described in [the wave](../WAVE.md).
