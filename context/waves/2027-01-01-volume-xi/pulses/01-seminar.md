# 01 · Build and test the seminar

Input `53e1d8cba1a35333e1f2e036d27817cb66359612` on main. Branch `codex/volume-xi`.
Before editing, `git rev-parse HEAD` matched origin/main and
`git status -sb` showed the new branch with no changes.

## Test

A single tensor factor can remember a sign at one prime and lose it at
another. Ask a reader to diagnose why, choose the next measurement and
check it on fresh data. Expand the ten meetings into full lessons with
individual practice, figures, solutions and concept cards. Reuse the same
question about loss of information through geometry, analysis, arithmetic
tensor examples and formal statements. End on a different family.

## Inputs and checks

The [active wave](../WAVE.md) records the input revision. Work ran in
the standalone Windows checkout on 2027-01-01 UTC. The checks used
Python 3.12.10, Node 24.16, Playwright 1.66.0 and Edge 159.0.4402.78.
The scratch directory below is ignored. The durable tests and the
[teaching review](../../../../curriculum-review.md#volume-xi-and-the-synthesis-path)
travel with the source.

    py -3.12 -X utf8 check_lessons.py
    py -3.12 -X utf8 check_study.py
    py -3.12 -X utf8 verify_examples.py
    py -3.12 -X utf8 check_seminar.py
    node check_tensor_labs.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node check_study_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node check_seminar_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

All 1,100 lessons had current fingerprints, passing reviews and a checked
example. The seminar adds a separate [example and exam check](../../../../check_synthesis.py).
Study validation covered 1,234 HTML pages, 22,107 local links, 1,100 concept
cards and 2,217 figures beyond the first book. The nine paths contain 28,
16, six sets of 32 and 48 steps. Both script settings passed for paths and
concepts. Keyboard reveals and visible terms passed at 360 and 1,250 px
for all 800 lessons from Volume IV onward. The 216 interactive experiments
include 22 new ones. The browser checked 16,256 states across two widths,
the reset action and the script-free initial diagrams.

The oral companion pairs the ten opening lessons with twenty prior readings.
The checks verified ten base counts and twenty extension counts. The print
check hid the marking guide and hints, left the questions visible and
restored the key afterward. See [delivery](03-edition.md) for served checks.

## Review findings

The six [review roles](../../../../.roles/ROLE.md) guide this editorial
pass. The scores are Codex assessments of the rendered pages.

| Lens | Observation, edit and test |
| --- | --- |
| Visual linear algebra | A label in 1007 crowded the figure. In 1099 the density panel needed additional space. Move the labels and recheck the plotted bounds at phone and desktop widths. Both passed. |
| Algebra and symmetry | In 1001–1010, compare the lost sign in even powers with the two signs paired by a swap. Check the whole quartic in both cases and change the second action. The three-cycle distinguishes the candidates. |
| Problem solving | Require a forecast before disclosure in 1100. Repeated parity and a nonzero but constant calibration give different failure modes. Direct counts check the new exam forecast at 593. |
| Abstraction and connections | Follow one choice through a marked fiber, a character filter, a tensor cut and an order of quantifiers. The two-place countermodel in unit 109 tests the implication in the wrong direction. The original lesson 1000 now offers a choice of continuing or returning to 901. |
| Mathematics and evidence | Separate computed prime classes from the theorem giving density. Identify the small moduli proved in the course and the theorem used for modulus 5,060. Keep the source comparison distinct from the twenty compiled examples below. |
| Browser and classroom | Recheck spacing and printed labels in 1041, 1072, 1084 and 1090. Give 1017 a distinct filename. Verify the concept links, diagrams, keys and return paths in both reading modes. |

The 100 new [scorecards](../../../../lesson-scores.json) average 30.32/32,
above the 29 target. Twelve scored 29, forty-four scored 30 and forty-four
scored 31. The minimum over all eleven volumes is 25. Lesson 1000 kept its
earlier score after the new handoff was reviewed. The earlier lessons retain
their filenames and concept anchors. The [follow-up table](../../../../curriculum-review.md#volume-xi-and-the-synthesis-path)
records a learner check for each of the twelve lowest-scoring pages.

Additional local print and layout probes ran against the final hundred.

    node .local/volume-xi/inspect.cjs 1001 1100 --show --print
    node .local/volume-xi/still.cjs 1001 1100 --still --print
    py -3.12 -X utf8 .local/volume-xi/printaudit.py
    py -3.12 -X utf8 synthesis_handout.py --fonts C:/Windows/Fonts

In both script modes, all 100 pages passed both widths. Each A4 batch had
72 two-page and 28 three-page prints. The 200 prints contained the expected
lesson and answer fragments. Inspected the eight rendered pages of
[Defend the probes](../../../../output/pdf/defend-the-probes.pdf).
The first four are student sheets. The last four give worked answers
and allocate 24, 24, 26 and 26 points. The file has 99,185 bytes and SHA-256
`f6c4e37d17721b6559eb77408cc67b63d8f44813e8c22e82c7b6c070ab11ed42`.

## Source reading and small proofs

    py -3.12 -X utf8 check_gln_sources.py --checkout C:/src/gln
    py -3.12 -X utf8 check_openai_sources.py --source-dir .local/volume-xi/openai --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources
    py -3.12 -X utf8 check_formal.py --lean .local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe

- [gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) at `9924a353b78b2920c20fdf585ae0e302d6206451` matched 3,858 configured names and 29 Results signatures as text. The check covered 112 source links in 60 lessons.
- [openai/math](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185) at `a2bbc6fd79ca59f967fa6599169d1e688ca75185` matched the 56 registered files, both supplied PDFs, eleven target and solution headers, 338 readings in 215 lessons and 68 guide links. Consulted the December 11 paper's Theorem A.1 and the December 14 paper's Theorem 1.3 and its supporting comparisons for the placement units.
- [TENSOR's Lean file](../../../../proofs/Seminar.lean) has SHA-256 `19f4fded56ce2a77a25b2daff1276912d449e4f138c1e1a6c3672f4400ac3a5d`. Its twenty sections match 1071–1090. Lean 4.34.1 at `5045d0056413266e57c625dcd7c365b10e377c52` checked all twenty. The Windows compiler archive had SHA-256 `457698d4e2132243e899ff32178d7ae63c16431d09ed9ad524d859c3581992af`. The axiom reports were empty for eighteen theorems. Only `evenBlind` and `exchangeFactors` reported `propext`. Lean rejected the false observation −6 for p = 13, d = 11 in a temporary copy. The standard offline check compares excerpts only.

Neither external proof development nor a research comparator ran. Independent
mathematical review, an observed oral defense, scoring by a second instructor
and delayed recall are still open. Continue with [SkillPaks](02-skillpaks.md).
