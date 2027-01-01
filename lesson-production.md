# TENSOR lesson production

The [1,300-lesson curriculum](curriculum.html) sets the reading order. Each of the 130 units ends with a workshop or capstone. Eleven shorter sequences select existing lessons. The [tensor path](tensor-path.html) has 28 steps, the [proof path](proof-path.html) has 16, and the [Langlands](langlands-path.html), [local to global](local-global-path.html), [geometry](geometry-path.html), [spectra](spectra-path.html), [tensors and geometry](convolution-path.html) and [Research](research-path.html) paths have 32 each. The [Synthesis](synthesis-path.html), [Recovery](recovery-path.html) and [Reciprocity](reciprocity-path.html) paths each have 48. Preserve lesson filenames and concept anchors when revising a unit. They supply the stable work IDs for FOLIO.

[Study routes](study-routes.json) records the order and teaching notes for units 11–130, the seven stages of the tensor path, the four stages of the proof path, the eight stages per path from Langlands through Research and the twelve stops each in Synthesis, Recovery and Reciprocity. Keep the twelve book guides, the curriculum, all eleven path pages and the in-lesson path links consistent with those records. The browser’s study checkmarks use lesson filenames. FOLIO keeps route-specific marks independently.

## Completed primes batch

This batch completes the bridge from the finite Euler product to the zero-pair plot. Three existing lessons already anchor it: [Factorization](euler-product.html), [Prime-Power Weights](prime-power-weights.html), and [Waves in the Primes](zeta-waves.html).

| Curriculum slot | Lesson to build | What the reader should be able to do |
| --- | --- | --- |
| 11 | [Complex powers on a log axis](complex-powers.html) | Recover the period of one zeta-zero contribution from its imaginary part. |
| 12 | [Dirichlet series and convergence](dirichlet-convergence.html) | Compare two sample series and bound a tail using the real part of s. |
| 13 | [From finite to infinite Euler products](infinite-euler-product.html) | Identify which terms a prime cutoff omits and explain why the omitted tail tends to zero. |

Slots 14 and 19 already use the results of this batch. The follow-up batch covers [analytic continuation](analytic-continuation.html), [the functional equation](functional-equation.html), and [the critical line](critical-line.html). [One Pair of Zeros](one-zero-pair.html) and the [assessed workshop](primes-workshop.html) complete the ten primes-unit slots. The geometry route now includes [extension of scalars](extension-of-scalars.html), [integral reduction](integral-reduction.html), and [projective coordinates](projective-coordinates.html). The geometry route continues with [smoothness](smoothness.html), [local rings](local-rings.html), and [morphisms](curve-morphisms.html). The [geometry workshop](geometry-workshop.html) completes the unit with a new curve, a coordinate change, and an eight-point assessment that connects point counts to Euler factors.

## Build and review one lesson

1. **Claim a curriculum slot.** Write down the motivating question, prerequisite concepts, and the exact output the learner carries into the next lesson.
2. **Draft the page.** Use the pattern in [One Curve](one-curve.html). Include a prediction, an example with intermediate steps, a graphic or activity that helps answer the question, and a different case with worked feedback.
3. **Review the actual page.** Use the [six roles](.roles/ROLE.md) and [rubric](lesson-rubric.md). Record evidence for each of the eight scores. Check the calculation, links, and the interaction or its printable alternative. Record classroom and research verification only when observed.
4. **Clear the gate.** The total must be at least 24/32, with at least 3/4 for purpose and correctness. Resolve any mathematical error or inaccessible core task flagged as a blocker.
5. **Link the lesson from its curriculum slot.** Add a scorecard to [lesson-scores.json](lesson-scores.json), including the reviewed page hash, evidence by dimension, the most important edit, any open blockers and the next review check. Scores describe the reviewed page. When the page changes, review it again before refreshing its hash.

Run the following checks from the TENSOR root with Python 3.12. The three core commands need only Python. The optional browser checks take a directory with Playwright in `node_modules` and a browser executable. The examples use an existing FOLIO checkout. To work independently, run `npm install --prefix .local/browser --no-save playwright@1.66.0 katex@0.19.5` with Node 24 and substitute `.local/browser` for `C:/src/FOLIO`. KaTeX is needed for figure capture.

    python check_lessons.py
    python check_study.py
    python verify_examples.py
    node check_tensor_labs.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node check_study_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

The score check looks for all 1,300 lessons and flags missing scorecards, scores below threshold, open blockers and edits made after scoring. The study check follows local links, checks route order and pairs new concept cards with their lessons. The example checks reproduce a selected result or counterexample and look for corresponding text in each of the 1,300 lessons. The first browser check exercises 279 experiments, including their initial script-free state. The second walks all eleven paths with and without scripts, checks marks against the curriculum and inspects the 1,000 lessons of Volumes IV–XIII at phone and desktop widths. These checks support editorial review. Mathematical proof and the eight rubric scores still require judgment.

For an independent arithmetic check, run `python check_twists.py`. It compares direct counts with a product expansion on 61 twists and evaluates a truncated central sum against a separate count of signed triples. Its last figure is a numerical diagnostic. Lessons 592–596 give the error bounds and the theorem needed for an exact conclusion.

For curves, run `python check_geometry.py`. It checks the finite fields used in the examples, counts curves in extensions, tests the trace and pair coefficients modulo the characteristic and verifies the moments on whole parameter sets. The family exam uses these field routines to check its inputs.

For eigenvalues, run `python check_spectra.py`. It checks paths through intermediate lattices, primitive-row averages, two coefficient expansions, finite incidences and diagonal and tensor products. The spectrum exam also checks its numerical inputs before printing.

For lattice fibers, tensor ranks and prime losses, run `python check_convolution.py`. It enumerates the small flags and compares the maximal minor, the equal-weight condition and the binary four-copy construction with direct calculations. The three-leg exam samples these checks before printing.

For the quartic comparison, run `python check_research.py`. It counts points over extension fields and checks the two eta products against independent data. The tests also cover the descent, the tail of the derivative series and the fixed precision in the tensor example. The quartic exam checks the two larger fields from its own question before printing.

For the [Grand Unified Seminar](synthesis-book.html), `python verify_examples.py` includes [100 seminar cases and the exam](check_synthesis.py). The checks count points, project prime classes, test tensor cuts and enumerate small witness choices. Run `python check_seminar.py` separately to test the oral guide for the first ten lessons.

Test one unit by choosing 111–120 for Recovery or 121–130 for Reciprocity. Each unit check reads the ten published-format lesson files and checks their review hashes, activity types, workshop scoring and example results. The complete example run also checks the 29/32 volume target and exam calculations.

    python -X utf8 verify_examples.py --recovery-unit 111
    python -X utf8 verify_examples.py --reciprocity-unit 121
    python -X utf8 verify_examples.py

Run `python -X utf8 check_formal.py` to compare the twenty [Seminar excerpts](proofs/Seminar.lean), thirty [Recovery labs](proofs/Recovery.lean) and thirty [Reciprocity labs](proofs/Reciprocity.lean) with their source files. The checker matches the [Recovery](proofs/checks/RecoveryPractice.lean) and [Reciprocity](proofs/checks/ReciprocityPractice.lean) instructor exercises to their lesson numbers. To compile the files and inspect all 128 student and 60 instructor axiom reports, supply a Lean 4.34.1 executable.

    python -X utf8 check_formal.py --lean /path/to/lean

The checker compiles a temporary copy of the student module before importing it into the instructor file. Each instructor theorem, such as `try1103`, tests a key calculation or implication from the fresh problem. Read its type for the exact scope. For instance, the fiber example in 1133 checks the integer instance of a real argument. Both instructor files stay out of the student download.

The compiler must reject five false claims in temporary copies. These change the sign at 13, change the height of a sheared vector, assume agreement on an unobserved class, flip a quadratic sign and give a false cyclotomic product. The research repositories have separate declarations, proofs and comparators.

The two-page handouts [Two ways to get zero](output/pdf/two-ways-to-get-zero.pdf) and [Defend the twist](output/pdf/defend-the-twist.pdf) ship with the source. The [Volume VI exam](output/pdf/defend-the-center.pdf), [Volume VII exam](output/pdf/defend-the-family.pdf), [Volume VIII exam](output/pdf/defend-the-spectrum.pdf), [Volume IX exam](output/pdf/defend-the-three-legs.pdf), [Volume X exam](output/pdf/defend-the-quartic.pdf), [Volume XI exam](output/pdf/defend-the-probes.pdf), [Volume XII exam](output/pdf/defend-the-reconstruction.pdf) and [Volume XIII exam](output/pdf/defend-the-splitting-rule.pdf) each have four student sheets and four pages of worked answers. Rebuild them on Windows using ReportLab and the specified local fonts. Print each learner sheet separately from its key.

    python proof_handout.py --fonts C:/Windows/Fonts
    python twist_handout.py --fonts C:/Windows/Fonts
    python center_handout.py --fonts C:/Windows/Fonts
    python family_handout.py --fonts C:/Windows/Fonts
    python spectrum_handout.py --fonts C:/Windows/Fonts
    python three_legs_handout.py --fonts C:/Windows/Fonts
    python quartic_handout.py --fonts C:/Windows/Fonts
    python synthesis_handout.py --fonts C:/Windows/Fonts
    python recovery_handout.py --fonts C:/Windows/Fonts
    python reciprocity_handout.py --fonts C:/Windows/Fonts

The ordinary checks run offline. For the separate source review centered on [Unit 49](correspondence-book.html#unit-49), [lesson 599](a-local-claim-in-the-source.html), [unit 66](geometry-book.html#unit-66), [unit 79](spectra-book.html#unit-79), the [Research comparisons](research-book.html#unit-96), [the Recovery comparison](three-jobs-in-one-recovery-proof.html) and [the reciprocity conventions](which-way-does-the-prime-turn.html), use a local clone of [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) containing the pinned commit and its parent.

    python check_gln_sources.py --checkout C:/src/gln

This reads Git objects without switching branches. It checks the two hashes in the [MIT report](https://math.mit.edu/~drew/gln/), the revision difference, configured names and axioms, the 29 Results signatures as text and the lesson links. It does not compile Lean, inspect actual axiom dependencies or establish the mathematical meaning of the predicates.

An independent [openai/math reading check](check_openai_sources.py) uses the [reviewed files and SHA-256 fingerprints](openai-source-files.json). Run it with a Git checkout containing the pin or a directory of original raw files in repository order. For a read-only fetch of the listed files, use `--online` in place of `--source-dir`.

    python check_openai_sources.py --source-dir C:/src/math
    python check_openai_sources.py --online --gln-checkout C:/src/gln --packet C:/src/TENSOR-sources

The two additional inputs are optional. The packet contains the two local December tensor PDFs. The gln comparison reads Git objects for the compiler and mathlib pins and three links on the [reading page](openai-math.html). Lesson numbers come from the curriculum. The checker verifies reading addresses, recorded PDF page ranges, the family 389 paper list, eleven pairs of theorem headers and the registered comparator settings. Refresh the page counts from the exact PDFs if changing editions. Treat these checks as source comparisons. Report any compiler, verifier or axiom evidence separately.

Run `python package_course.py` to make the standalone browser edition in `TENSOR-1300.zip`. It runs the three Python checks, follows the local links from the home page and verifies the bytes of each archived file. The ZIP uses LF for text so Git checkout line endings do not change its fingerprint. It includes the license text and preserves the original bytes of the PDFs. Keep the generated ZIP outside version control. This package is separate from the FOLIO export.

## Publish the browser edition

Run `python -X utf8 check_repository.py --site .local/site` with a new output
directory. Serve that directory locally and open the course, download and
[oral guide](docs/proposals/grand-unified-seminar.html). The site contains
the files from the checked student ZIP, the ZIP, its SHA-256 checksum,
the oral guide and [SkillPaks](docs/skillpaks.md). The two optional browser
companions stay outside the student archive. The site adds a relative download link. The extracted edition
needs no server or new download. All thirteen books, ten handouts
and three Lean sources travel with the student.

[Course verification](.github/workflows/course.yml) repeats this on a clean
Linux runner. It rebuilds `TENSOR-1000.zip` from
`53e1d8cba1a35333e1f2e036d27817cb66359612`, `TENSOR-1100.zip` from
`14e322535c06ef0ebbb0c04cb4d6715706c8732d` and `TENSOR-1200.zip` from
`31c5e78575c9510acf8341d7320ca3680d6076da`. It verifies all four digests
to preserve existing download links. Only a successful push to this repository's main branch can
deploy the staged files to GitHub Pages. Inspect the live home, a lesson,
a concept link, the seminar and the downloaded ZIP before sharing a new edition. For a local preview, serve
the generated directory using `python -m http.server 8858 --bind 127.0.0.1 --directory .local/site`.
Run these checks in a second terminal. Replace the last argument with
`https://giodl73-repo.github.io/TENSOR/` to exercise public delivery.

    node check_delivery_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:8858/
    node check_seminar_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:8858/
    node check_skillpaks_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:8858/

## Verify repository and search changes

Follow the [SEARCH replay](docs/search/README.md) when editing the concept
or lesson filters, list structure or link destinations. Check the first
unavailable number when the course count changes. The public workflow pins
CHARTER for both the search check and the repository acceptance check.

    cargo run --locked --manifest-path ../charter/tools/charter-repo/Cargo.toml -- check . --json

## Record the reviewed revision

From the TENSOR root, use Python to print the page fingerprint. Replace `LESSON.html` with the file being reviewed:

    python -c "from hashlib import sha256; from pathlib import Path; print(sha256(Path('LESSON.html').read_bytes().replace(bytes([13,10]), bytes([10]))).hexdigest())"

The fingerprint normalizes line endings so the same review can be checked from Windows and Unix. The score registry covers all linked lessons. Their scores are editorial readiness judgments. Classroom rehearsal remains pending.

## Export to FOLIO

FOLIO opens TENSOR's portable HTML by default for lessons, concepts, and routes. The catalog preserves stable work IDs, verifies each file by length and SHA-256, and retains the generated Markdown edition. Concepts and routes use FOLIO's native related-item links, including in the script-free Android view.

TENSOR uses the [FOLIO portable HTML contract](https://github.com/giodl73-repo/folio/blob/main/docs/portable-html.md) and the course theme in course.css. Figures use green for the mathematical object and rust for a selected value, with labels and captions carrying the same information. The HTML keeps each graph inside the reading flow. The exporter supplies default figures and answers in the script-free view, and embeds MathML for annotated equations.

Install Playwright and KaTeX as above and install beautifulsoup4, markdownify and Pillow in the Python environment used for the export. From the TENSOR root, generate the local staging folder and verify it.

    node capture_folio_snapshot.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" .local/tensor-figures
    python export_folio.py --drive-folder .local/tensor-drive/TENSOR --catalog .local/catalog/tensor/reading.json --fonts C:/Windows/Fonts --figures .local/tensor-figures
    python check_publication.py --drive-folder .local/tensor-drive/TENSOR --catalog .local/catalog/tensor/reading.json
    node check_folio_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" .local/tensor-drive/TENSOR .local/catalog/tensor/reading.json

All three 48-step paths exceed the reader's limit of 40 items per checklist. Each stays whole in the browser. In FOLIO, follow two linked lists of 24. At stop 6 in Synthesis, move from **Recover the sign** to **Defend the probes**. At stop 6 in Recovery, move from **What traces forget** to **What primes reveal**. In Reciprocity, continue from **Measure a prime** to **Assemble the places**. The second list in each pair starts at stop 7.

When extending the course, save the preceding reading catalog first. Pass `--previous-catalog PATH` to `check_publication.py` to compare work IDs, lesson order and earlier checklists.

The final browser command opens the staged HTML files in isolated frames without a server. It tests each item at phone width with scripts on and off, then in two columns at 80% text size. Use the FOLIO app itself to check reading controls, saved route progress and the text edition.

The publication check also compares the worked research paragraphs from the earlier lessons with both portable HTML versions and the Markdown edition. Portable pages keep the citation titles. The text edition carries the full reading addresses. The check uses only the lesson source and staged files.

The score gate runs before export. Re-capture after editing a lesson and updating its review. To refresh only the affected illustrations, append the source filenames to the capture command. Use data-tex for inline math or data-tex-display on a formula paragraph. Review the rendered math against the browser source. Verify the regular view, the script-free view and the Markdown fallback. Check that all 1,300 lessons, 1,300 concepts and 145 routes open and that previous and next follow the selected route.

The staging folder mirrors the eventual Google Drive TENSOR folder. Verify the staged files at the same relative paths under the mounted Drive folder before publishing OCTAVO metadata. Keep earlier digest-qualified files around while their editions are retained. PDF can be a separate print edition.
