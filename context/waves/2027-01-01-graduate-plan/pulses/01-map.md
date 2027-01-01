# 01 · Map graduate study

TENSOR input `14e322535c06ef0ebbb0c04cb4d6715706c8732d`, local branch
`codex/graduate-roadmap`. `git fetch origin main` and
`git rev-parse HEAD origin/main` agreed on the input. `git status -sb`
was clean before the branch was created.

Plan all 900 slots with a ten-lesson unit, main activity and level for each.
Check the first handoff at 1100, every book crossing and the last defense.
Retain the three SkillPaks per level and distinguish XP from assessment.
The [preceding wave](../../2027-01-01-volume-xi/WAVE.md) owns the released
course. Record scope, commands, rejection checks and outstanding evidence here.

## Result

The [plan](../../../../docs/proposals/graduate/README.md) groups the
900 proposed objectives into 90 units and 36 levels with 4, 6, 6, 8, 6
and 6 stripes. The [standalone map](../../../../docs/proposals/graduate/index.html)
offers a full route and 108 SkillPaks. The [print guide](../../../../output/pdf/graduate-roadmap.pdf)
ends with a stripe record. The published course stops at 1100.

At the first handoff, [lesson 382](../../../../what-a-repeated-root-hides.html)
already had a Jordan block and [658](../../../../trace-without-an-invariant-complement.html)
already had additivity. The new problem asks for the power law and an
obstruction to an equivariant section in Lean. Each level now links an
earlier problem to a specific new question. A final calibration at 1991
returns to the counts of eight before a student chooses a fresh case.

## Reproduce the map

Run at the root of standalone TENSOR. The reviewed proposal directory is
Git tree `11757d82121df369b206216314ecfaeb3bc9b218`. The guide is Git blob
`71ecbb67e6d9c15554015552a45ebc150a1e4404`. The base is the merge at
`14e322535c06ef0ebbb0c04cb4d6715706c8732d`.

```powershell
py -3.12 -X utf8 docs/proposals/graduate/plan.py --write
py -3.12 -X utf8 docs/proposals/graduate/plan.py
py -3.12 -X utf8 docs/proposals/graduate/print_guide.py --fonts C:/Windows/Fonts
py -3.12 -X utf8 docs/proposals/graduate/check_evidence.py --pdf --lean .local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe
node docs/proposals/graduate/check_browser.cjs .local/browser "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
py -3.12 -X utf8 count_points.py 5 7
```

- The generated map matched the inputs. All 900 numbers and objectives
  were distinct. The full split was 450 math, 270 Lean and 180 research.
  The 432 selected readings gave 216, 130 and 86 respectively. The checks
  rejected 12 damaged plans and two broken maps. Every SkillPak includes
  math and Lean. Every level includes research on the short route.
- ReportLab 5.1.0 produced 12 pages. pypdf 6.0.0 matched all 36 trials,
  90 unit titles, 108 SkillPaks, 432 chosen numbers and 63 links to 53
  earlier pages. Rendered with Poppler using
  `pdftoppm -png -scale-to-x 505 -scale-to-y -1 -f 1 -l 12 output/pdf/graduate-roadmap.pdf .local/graduate-plan/tmp/pdfs/b`.
  Checked the cover, nine volumes, defense brief and stripe record.
- Lean 4.34.1 `5045d0056413266e57c625dcd7c365b10e377c52` accepted the
  [local example](../../../../docs/proposals/graduate/Shear.lean).
  The first attempt left a cancellation step open. After supplying the
  step explicitly, the equal diagonal sums, fixed line and section
  obstruction used only `propext`. The moving-vector proof used no axioms.
  Replacing its inequality by equality in a temporary copy failed because
  Lean proved that equality false. The checked example concerns integers.
  The separate dimension argument concerns rational vector spaces.
- Node 24.16.0 and Playwright 1.66.0 in headless Edge covered all 37
  preview states from Black IV to Platinum VI, all book and belt filters,
  18 shear inputs and an incorrect prediction. Covered the keyboard,
  direct links into closed levels, the 1100 and 2001 exclusions, reset,
  the closing problem, both CSV downloads, an exact Lean source download
  and script-free browsing. A test initially read a detail before its
  hash event. It now waits for the panel. At 320 pixels with text doubled
  the first layout overflowed by 73 pixels. Reflow fixed it. Tests passed
  at widths 320, 390, 640, 768, 1024 and 1200 with 100%, 150% and 200% text.
  No external page requests, script errors or saved campaign state.
- A separate read-back of the full browser export with Python
  `csv.DictReader` matched all 18 columns on all 900 rows to the plan.
  The curve command returned 8 points at both primes and traces -2 and 0.

## Source boundaries

```powershell
py -3.12 -X utf8 check_gln_sources.py --checkout C:/src/gln
py -3.12 -X utf8 check_openai_sources.py --source-dir .local/volume-xi/openai --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources
```

The gln object check at `9924a353b78b2920c20fdf585ae0e302d6206451`
covered 3,858 names and 29 textual Results signatures. The openai/math
check at `a2bbc6fd79ca59f967fa6599169d1e688ca75185` matched 56 file
hashes, 11 target and solution headers and both packet PDFs. The formal
reading returns to the [gln parameter declarations](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L4073-L4083)
and the [openai/math witness order](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/LanglandsFunctoriality.lean#L310-L325).
These observations cover source identity and statements. The upstream
Lean builds, comparators, axiom audits and substantive proof reviews remain open.

## Remaining evidence

Teach the first problem, then retest with a changed shear and coefficient
field. Collect learner and second-reader feedback before assigning lesson
scores. Research supervision, actual workload, assistive technology and
physical mobile testing, the other proposed activities, a save migration
and any release remain future work. XP cannot establish the defense.
