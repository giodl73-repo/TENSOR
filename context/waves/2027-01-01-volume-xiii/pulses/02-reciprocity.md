# 02 · Local fields and reciprocity

## Review record

The [course at 1200](https://github.com/giodl73-repo/TENSOR/commit/31c5e78575c9510acf8341d7320ca3680d6076da)
is the comparison revision. The [graduate plan](../../../../docs/proposals/graduate/plan.json)
sets the ten units and the order of the 48 main readings. The
[book](../../../../reciprocity-book.html) teaches six new mathematics
lessons and three Lean labs in each unit. The tenth lesson is an
eight-point research workshop. On the [shorter route](../../../../reciprocity-path.html)
the split is 28 mathematics, 15 Lean and five workshops.

Read each row as a handoff. Lab states count the actual selections at
360 and 1250 pixels together. A4 pages count the ten printed lessons,
including worked answers. The mean uses the [eight dimensions](../../../../lesson-rubric.md).

| Unit | Reusable test | States | A4 pages | Mean out of 32 |
| --- | --- | ---: | ---: | ---: |
| [121](../../../../reciprocity-book.html#unit-121) | Can two branches agree through one precision and separate at the next? | 148 | 23 | 29.80 |
| [122](../../../../reciprocity-book.html#unit-122) | Distinguish local fields of the same degree by their measuring scales. | 162 | 26 | 29.80 |
| [123](../../../../reciprocity-book.html#unit-123) | Check the index before using a reduction to factor a prime. | 292 | 24 | 29.90 |
| [124](../../../../reciprocity-book.html#unit-124) | Read the displacement of a uniformizer one digit deeper. | 50 | 25 | 29.60 |
| [125](../../../../reciprocity-book.html#unit-125) | Separate the fixed determinant from the weighted loss of dimensions. | 144 | 25 | 29.80 |
| [126](../../../../reciprocity-book.html#unit-126) | Test the valuation and the unit of a proposed norm separately. | 190 | 24 | 29.90 |
| [127](../../../../reciprocity-book.html#unit-127) | Use a cubic example to distinguish two reciprocity conventions. | 168 | 26 | 29.90 |
| [128](../../../../reciprocity-book.html#unit-128) | Exhibit or rule out a ray generator with the required signs. | 200 | 25 | 29.90 |
| [129](../../../../reciprocity-book.html#unit-129) | Put back the missing local factor of a principal idele. | 250 | 26 | 30.00 |
| [130](../../../../reciprocity-book.html#unit-130) | Separate norm compatibility from a conditional class-number forecast. | 140 | 26 | 30.10 |

    py -3.12 -X utf8 .local/volume-xiii/finalrun.py
    py -3.12 -X utf8 .local/volume-xiii/print_inventory.py
    py -3.12 -X utf8 .local/volume-xiii/continuity.py
    py -3.12 -X utf8 .local/volume-xiii/negative-unit.py
    121..130 | ForEach-Object { py -3.12 -X utf8 verify_examples.py --reciprocity-unit $_ }
    py -3.12 -X utf8 verify_examples.py --recovery-unit 111
    py -3.12 -X utf8 check_lessons.py
    py -3.12 -X utf8 check_study.py
    py -3.12 -X utf8 verify_examples.py
    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node check_tensor_labs.cjs C:/src/FOLIO $edge
    node check_study_browser.cjs C:/src/FOLIO $edge

Commands below `.local` are authoring and inspection records for this
machine. The maintained Python and browser checks work directly on
the committed files. The local final pass opened all 100 lessons with
scripts, keyboard reveals and reset, checked the starting state without
scripts and printed all 100. Each print had two to four pages. All
250 pages had text inside the sheet. The 33 new labs covered 1,744
states. The full 279-lab run checked 19,290 states with resets and
static diagrams.

The [scorecards](../../../../lesson-scores.json) record 100 distinct
revision notes and next checks. Nine lessons scored 28, seventeen 29,
fifty-two 30 and twenty-two 31. The volume averaged 29.87/32. The full
course averaged 29.35/32, range 25–31. The [classroom review](../../../../curriculum-review.md#volume-xiii-and-the-reciprocity-path)
prioritizes the nine lower scores. Browser marks remain at three pending
real learner and instructor feedback.

The comparison with the base retained all 1,200 lesson addresses.
Only [1200](../../../../workshop-what-traces-determine.html) gained a
forward link and new review hash. The earlier 120 concept books differ
only in the navigation total. All prior guide records, paths, 84
encounters and 28 trial records agree. Every new activity type and
SkillPak reading matches the plan.

## Proof and source checks

    $lean = ".local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe"
    py -3.12 -X utf8 check_formal.py --lean $lean
    py -3.12 -X utf8 check_gln_sources.py --checkout C:/src/gln
    py -3.12 -X utf8 check_openai_sources.py --source-dir .local/volume-xi/openai --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources

Lean 4.34.1, commit `5045d0056413266e57c625dcd7c365b10e377c52`,
checked the [59 new theorems](../../../../proofs/Reciprocity.lean) and
[30 instructor exercises](../../../../proofs/checks/ReciprocityPractice.lean).
All 188 individual dependency reports across the three volumes agreed
with the inventories in [the checker](../../../../check_formal.py).
Five deliberately false claims failed, including `sign7 3 = 1` and
`triple163 41 = 59`. Read each type to distinguish a finite example,
a conditional implication and a theorem about all inputs.

The [gln reading check](../../../../check_gln_sources.py) used Git objects at
`9924a353b78b2920c20fdf585ae0e302d6206451`. It compared 3,858
names and 29 signatures, with 123 links in 69 lessons. Seven new
lessons include [the fixed-space determinant](../../../../two-different-frobenius-lifts.html)
and [the principal product](../../../../from-local-arrows-to-one-product.html).
The [openai/math check](../../../../check_openai_sources.py) read 56
files from `a2bbc6fd79ca59f967fa6599169d1e688ca75185`, including the
two byte-matched papers, and compared eleven target and solution headers.
It checked 348 readings in 223 lessons and 68 guide links. Compare
[1247](../../../../two-different-frobenius-lifts.html),
[1264](../../../../which-way-does-the-prime-turn.html) and
[1270](../../../../workshop-opposite-artin-tables.html) for the distinction
between a chosen lift and its inverse. Neither research project was
compiled or audited for axioms in this course release.

## Failure cases and recovery

The local negative test copied the first unit into a temporary directory,
changed the sign of the depth in the solution at 1201 and checked for
a stale hash. Replacing the hash still failed the content check. Low
correctness, missing evidence, an open blocker, a missing next check,
a missing Lean block and failed or skipped examples were all rejected.
In memory, the formal checker rejected a proof shortcut, changed section
number, extra theorem and mismatched excerpt. Incorrect W1 and Level 32
keys, reordered lessons, a reversed checklist and a missing license also
failed. All 18 controls passed after isolating both course and page
roots in the package fixture. Restored inputs passed.

## Written defense

    py -3.12 -X utf8 reciprocity_handout.py --fonts C:/Windows/Fonts
    py -3.12 -X utf8 .local/volume-xiii/paper_readback.py output/pdf/defend-the-splitting-rule.pdf

[Defend the splitting rule](../../../../output/pdf/defend-the-splitting-rule.pdf)
has four student pages, four separate teacher pages, eight bookmarks and
100 points. Check the branch modulo 343, reconstruct a wild factor before
and after a twist, compare two local maps and change the discriminant to
−11. Readback, rendered pages and the [exam calculations](../../../../check_reciprocity.py)
passed. SHA-256
`652dd57432ecba19cff89796c3db26f9de6a6869af8169766413b686d7ec62fb`.

Ask another instructor to score the argument about two and the real place.
Collect independent mathematical review and a delayed attempt on new data.
