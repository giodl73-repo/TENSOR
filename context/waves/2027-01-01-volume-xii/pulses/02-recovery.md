# 02 · Lessons 1101–1200

The starting tree is `faf067c5b7292c21a90e3fb2d020a2c1842484a8`.
[Unit 111](01-identity.md) supplied the first test. The
[book](../../../../recovery-book.html) follows the first ten units of
the [graduate proposal](../../../../docs/proposals/graduate/plan.json).
The [short path](../../../../recovery-path.html) has 48 readings.
The full volume has 60 mathematics lessons, 30 Lean labs and ten
research workshops. Each workshop poses a new case worth eight points.
The [teaching notes](../../../../instructor.html#recovery-workshops) describe
what to listen for. A student can use the entire volume without SkillPaks.

## Unit decisions

Each row covers ten lessons and ten concept cards. The state count includes
every combination of lab controls at two widths. Print pages include
revealed answers. The means are editorial scores out of 32.

| Unit | Workshop and check | Mean | States | A4 pages |
| --- | --- | ---: | ---: | ---: |
| 111 | [Transport the eigenspace](../../../../workshop-beyond-the-trace.html) after a basis change. | 29.80 | 110 | 24 |
| 112 | [Classify a triangular family](../../../../workshop-when-the-join-splits.html), including the singular parameter. | 29.90 | 92 | 25 |
| 113 | [Cycle the three lines](../../../../workshop-three-lines-on-trial.html) and explain why averaging fails. | 30.00 | 112 | 26 |
| 114 | [Test a commuting operator](../../../../workshop-the-real-quarter-turn.html) before and after extending scalars. | 30.40 | 124 | 24 |
| 115 | [Restrict to a subgroup](../../../../workshop-a-subgroup-in-the-dark.html) and check the intersection of fixed spaces. | 30.40 | 154 | 25 |
| 116 | [Change the cubic](../../../../workshop-replace-the-cubic.html) and retest the group argument. | 30.50 | 136 | 25 |
| 117 | [Test inertia](../../../../workshop-a-broken-orbit-at-twenty-three.html) using a second integral generator. | 30.50 | 118 | 25 |
| 118 | [Find the missing class](../../../../workshop-a-prime-the-examiner-missed.html) and separate two genuine characters. | 30.40 | 112 | 26 |
| 119 | [Change the lattice](../../../../workshop-same-factors-different-lattices.html) and compare fixed dimensions after reduction. | 30.40 | 168 | 25 |
| 120 | [Defend the theorem](../../../../workshop-what-traces-determine.html), then change the quotient and the field. | 30.40 | 164 | 26 |

## Review and reproduction

The initial candidate came from a Git archive of the starting tree.
The private writing tools ran `py -3.12 -X utf8 .local/volume-xii/unitcheck.py N`
on completing each unit N, in order from 111 to 120. A second reading found
answers depending on closed hints. The revisions made the input pairs,
rational-root test, conjugating element, lattice update and local maps
explicit. At 1200 the reader can now check the three roots at 101, the
single root at 7 and the absence of roots at 3. The independent example
check recomputes them. The local second pass
`py -3.12 -X utf8 .local/volume-xii/revise.py` reran all ten units.
Only ten of the first draft's hundred lesson fingerprints changed.

To reproduce the course checks from a checkout, run these commands in
PowerShell. The browser tools use the Playwright installation in FOLIO.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    foreach ($u in 111..120) { py -3.12 -X utf8 verify_examples.py --recovery-unit $u }
    py -3.12 -X utf8 check_lessons.py
    py -3.12 -X utf8 check_study.py
    py -3.12 -X utf8 verify_examples.py
    node check_study_browser.cjs C:/src/FOLIO $edge
    node check_tensor_labs.cjs C:/src/FOLIO $edge

The [review registry](../../../../lesson-scores.json) contains eight
scores, evidence, an edit and a next check for each lesson. All 100
new pages passed. Two scored 28, eleven scored 29, 45 scored 30 and
42 scored 31. The new mean was 30.27. The browser and teaching score stays
at three pending classroom evidence. The full course has 1,200 reviewed
lessons and examples.

Two additional inspections used the local authoring directory.

    py -3.12 -X utf8 .local/volume-xii/continuity.py
    py -3.12 -X utf8 .local/volume-xii/negative-unit.py

The first compared an archive of the planning revision with the
checkout. All 1,100 earlier names, nine earlier short paths and 1,099
earlier lesson pages and reviews stayed unchanged after normalizing line
endings. Workshop 1100 adds the forward link. The three planned refreshers
at 229, 1072 and 1100 are available in the book. The level assignments,
ten unit titles, 100 activity types, twelve SkillPak titles and all 48
readings match the original map. The shorter path selects 29 mathematics
lessons, 13 Lean labs and six workshops. Each new review has its own edit
note and follow-up question.

The second used isolated copies and in-memory mutations. To reproduce
the central test, replace “the vectors with y = 0” with “the vectors with
x = 0” in a temporary copy of 1101, then run the unit check. The review
fingerprint failed. Even after updating the temporary fingerprint, the
page no longer reported the independently calculated answer. Further
rejections covered a low correctness score, absent evidence, an open
blocker, a missing next check, a missing lab, a failed calculation, an
omitted calculation and four malformed proof files. All thirteen failed
for the expected reason. The unchanged inputs passed again.

The per-unit browser runs used Edge at 360 and 1250 px with scripts
on and off. They exercised predictions, hints, worked answers, resets
and static diagrams. They checked math and figure bounds and rendered
each lesson to A4. The 100 lessons have 200 explanatory figures and
30 interactive experiments, with 1,290 control states. The print
readback found text within bounds on all 251 sheets. Visual review
covered all 200 figures. The course-wide experiment run exercised
17,546 states.

## Proof and source checks

    $lean = ".local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe"
    py -3.12 -X utf8 check_formal.py --lean $lean
    py -3.12 -X utf8 check_gln_sources.py --checkout C:/src/gln
    py -3.12 -X utf8 check_openai_sources.py --source-dir .local/volume-xi/openai --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources

The local compiler was Lean 4.34.1 at
`5045d0056413266e57c625dcd7c365b10e377c52`.
All twenty seminar excerpts and thirty Recovery excerpts match
their source files. The [audit](../../../../check_formal.py) checks
each axiom report for the twenty seminar theorems and 49 theorems
in [Recovery.lean](../../../../proofs/Recovery.lean). It also compiled
[30 instructor checks](../../../../proofs/checks/RecoveryPractice.lean)
against a freshly built copy of that module. Each `try` declaration
checks a key step of the new case in its numbered lab. The two pages
scoring 28 received particular attention. At 1103 the first projection
alone can pass a wrong answer. At 1113 the addition and identity laws
give the inverse for every integer action. A constant move satisfies
only the first of these two laws on the plane.

The audit rejected the false signed observation at 13, the wrong height
in `shear (-5, 2) = (-3, -5)` and the false equality on an unobserved
three-cycle. Lean prints `Move.r` for the last class representative.
The check uses that spelling so it distinguishes a false claim from a
compilation error. The new theorems use at most `propext` and
`Quot.sound`. Nine instructor checks use no axioms, fifteen use
`propext` alone and six use both. The rank interval at 1186 enumerates
the eight and seven permitted candidates directly. The instructor
file stays separate from the student download.

The exercise checks have explicit limits. At 1133 the integer model tests
the fiber argument. The student still explains why it holds over the
reals. At 1199 the calculation over the integers checks the power formula
and the intertwining relation. Invertibility after rescaling requires
the stated field assumption. The class-coverage and multiplicity
implications accept their explicit premises. Lean does not prove
Chebotarev here.

The gln check read `9924a353b78b2920c20fdf585ae0e302d6206451`
and verified 114 links in 62 lessons. The openai/math check read
56 files at `a2bbc6fd79ca59f967fa6599169d1e688ca75185`, compared
eleven theorem headers and checked 343 readings across 220 lessons.
Both packet PDFs matched. Five new lessons use StrongArtin, with
[1195](../../../../three-jobs-in-one-recovery-proof.html) and 1200
also reading the degree convention in gln. These are source comparisons.
Neither research development was compiled or audited for axioms here.

## Written defense

    py -3.12 -X utf8 recovery_handout.py --fonts C:/Windows/Fonts
    py -3.12 -X utf8 .local/volume-xii/paper_readback.py output/pdf/defend-the-reconstruction.pdf
    py -3.12 -X utf8 .local/volume-xii/print_inventory.py

[Defend the reconstruction](../../../../output/pdf/defend-the-reconstruction.pdf)
pairs four student sheets with a key on pages 5–8. Each set totals
24 + 24 + 26 + 26 = 100 points. The third sheet initially exceeded
the usable height. Shortening its instructions preserved writing space.
Readback with PyMuPDF and pypdf and a rendered review checked eight
pages, eight outline entries, part labels, marks and margins. The
[same calculation checks](../../../../check_recovery.py) cover the
answer data and the bounded-dimension repair. The final PDF has SHA-256
`fada9372185add4279cc18f20a0d47391b91b1600ca25dcd94688065c2809eae`.
The local readback and print inventory are inspection tools. To repeat the print review without
them, print the lessons to A4 and inspect every sheet with answers open.

Ask an independent instructor to mark a fresh defense and a learner to
try another cubic a week later. No retention, accessibility study,
research-verification or classroom result is inferred from these checks.
