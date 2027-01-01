# TENSOR

[Open the course](https://giodl73-repo.github.io/TENSOR/) · [Download the 1,300-lesson edition](https://giodl73-repo.github.io/TENSOR/TENSOR-1300.zip) · [Play SkillPaks](https://giodl73-repo.github.io/TENSOR/skillpaks/) · [Start Volume XIII](https://giodl73-repo.github.io/TENSOR/reciprocity-book.html)

How can eight points on a curve predict a coefficient in a modular form?
Take the curve y² = x³ − x. It has eight points over both the field of five
elements and the field of seven elements. Over the two quadratic extensions,
the counts are 32 and 64. Work out what changed in
[One curve](https://giodl73-repo.github.io/TENSOR/one-curve.html), [Two routes](https://giodl73-repo.github.io/TENSOR/euler-factor.html) and
[Frobenius](https://giodl73-repo.github.io/TENSOR/frobenius.html).

## Open the course

[Start in your browser](https://giodl73-repo.github.io/TENSOR/) or extract the [offline ZIP](https://giodl73-repo.github.io/TENSOR/TENSOR-1300.zip) and open `TENSOR/index.html`.
Use the [course home](index.html) in a checkout or browse the
[1,300 illustrated lessons](https://giodl73-repo.github.io/TENSOR/curriculum.html) across thirteen volumes,
[eleven study paths](https://giodl73-repo.github.io/TENSOR/index.html#study-paths) and [1,300 concept cards](https://giodl73-repo.github.io/TENSOR/index.html#concepts).
See [the active wave](context/waves/PHASES.md) for release status.

### Run the example

With Python 3.12 or later, run this from the repository root.

    python count_points.py 5 7

Both counts are eight. Subtract from p + 1 to get the traces −2 and 0.
Try the command with 2 to see why the example requires an odd prime.
Then predict the result at 13 and check it.

To share progress across guides, serve the checkout from one address.

    python -m http.server 8858 --bind 127.0.0.1

[Open the local course](http://127.0.0.1:8858/). Stop the server with Ctrl+C.
FOLIO keeps its own record for each route.

To give someone just the course, run `python package_course.py`. Extract
`TENSOR-1300.zip` and open `TENSOR/index.html`. The exercises, guides and
printable exams work offline. External readings need a connection.
Verify the [1,300-lesson download checksum](https://giodl73-repo.github.io/TENSOR/TENSOR-1300.zip.sha256).
The [1,200-lesson Recovery edition](https://giodl73-repo.github.io/TENSOR/TENSOR-1200.zip) and [its checksum](https://giodl73-repo.github.io/TENSOR/TENSOR-1200.zip.sha256) remain at their original addresses.
Classes using the [1,100-lesson seminar edition](https://giodl73-repo.github.io/TENSOR/TENSOR-1100.zip) can still [verify its checksum](https://giodl73-repo.github.io/TENSOR/TENSOR-1100.zip.sha256).
The [original 1,000-lesson edition](https://giodl73-repo.github.io/TENSOR/TENSOR-1000.zip) and [its checksum](https://giodl73-repo.github.io/TENSOR/TENSOR-1000.zip.sha256) remain available for classes already using it.

## SkillPaks

[Play the optional pilot](https://giodl73-repo.github.io/TENSOR/skillpaks/) or open
[the map in a checkout](skillpaks/index.html). Start at White I. Pick a
SkillPak, solve a fresh problem and explain your reasoning. Three SkillPaks
open a trial. Each trial earns a stripe. White, Gold, Green, Blue and Purple
each span four levels. Completing Level 20 earns Black Belt.

**Already a Black Belt?** [Go to Level 21](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-21).
The Obsidian Meridian adds four optional stripes and an eclipse dial at
Level 24. Your belt and earlier progress carry over. You can preview the
map and practice before earning the stripes.

**Finished the seminar?** [Start Red I](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-25).
The first trial at the slanted gate asks you to prove a formula for every
step. Four Red stripes take you to Level 28, the ruby prism and 2,800 XP.
On the same site and browser, your Level 24 character resumes at Red I.
To change devices, export your save and import it on the new character sheet.

**Finished Red IV?** [Enter the Harbor of Bells](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-29).
Your Level 28 character keeps the ruby prism and begins Copper I. Four
trials take you to 3,200 XP. Copper has six stripes, with V and VI planned
for Volume XIV.

The campaign has 96 SkillPaks covering First Class and all 95 stops on the eleven paths.
Search the library for any lesson or roll a side quest in a ten-lesson unit.
Your class changes the suggested starting point. Rolls select optional
practice. The pilot checks short answers. You or a partner check the
explanations. Export your character to keep a copy of your progress and
notes. The course ZIP and FOLIO reading records stay separate.

See the [player and teaching guide](docs/skillpaks.md) for the level plan,
party exercises, save format and checks.

## The Grand Unified Seminar

Two curves each have 320 points over the field with 17² elements. Would
counting over the field with 17⁴ elements tell them apart? In [lesson 1001](https://giodl73-repo.github.io/TENSOR/two-curves-one-archive.html)
you recover two possible answers for the original count. Design a better
test, then try to identify one of four hidden curves in [workshop 1100](https://giodl73-repo.github.io/TENSOR/workshop-defend-the-probes.html).

- Read [all 100 lessons](https://giodl73-repo.github.io/TENSOR/synthesis-book.html) or follow the [48-lesson Synthesis path](https://giodl73-repo.github.io/TENSOR/synthesis-path.html) in twelve stops.
- Test a claim about signs in [twenty small Lean proofs](proofs/Seminar.lean). The proofs cover the seminar models. Research claims have their own hypotheses and evidence.
- Teach with [ten workshops](https://giodl73-repo.github.io/TENSOR/instructor.html#synthesis-workshops) and [Defend the probes](https://giodl73-repo.github.io/TENSOR/output/pdf/defend-the-probes.pdf). Give out pages 1–4 and keep the worked key on pages 5–8.
- For discussion, the [ten oral meetings](https://giodl73-repo.github.io/TENSOR/docs/proposals/grand-unified-seminar.html) pair twenty earlier readings with lessons 1001–1010. This companion stays outside the student ZIP.

## Volume XII · What traces determine

A machine either returns each vector unchanged or sends (x, y) to
(x + y, y). Both power traces read two, forever. Which single input
would tell you what the machine does? What if someone hid the basis?

- [Start at 1101](https://giodl73-repo.github.io/TENSOR/the-second-input.html), work through the [ten units](https://giodl73-repo.github.io/TENSOR/recovery-book.html)
  or take the [48-lesson Recovery path](https://giodl73-repo.github.io/TENSOR/recovery-path.html).
- [Check a proof](https://giodl73-repo.github.io/TENSOR/a-pair-with-negative-height.html) in the [30 Lean labs](proofs/Recovery.lean).
  Change an input, predict a failure and explain which hypothesis matters.
- [Compare the gln and openai/math conditions](https://giodl73-repo.github.io/TENSOR/three-jobs-in-one-recovery-proof.html).
  Explain how good primes recover an existing action and why constructing
  a matching object requires another argument.
- [Defend the result at 1200](https://giodl73-repo.github.io/TENSOR/workshop-what-traces-determine.html).
  The [instructor guide](https://giodl73-repo.github.io/TENSOR/instructor.html#recovery-workshops) includes ten
  workshops. In the repository, [check a key step in each lab exercise](proofs/checks/RecoveryPractice.lean)
  with the [compiler instructions](lesson-production.md#build-and-review-one-lesson).
  [Defend the reconstruction](https://giodl73-repo.github.io/TENSOR/output/pdf/defend-the-reconstruction.pdf)
  has four student sheets followed by the four-page key.

## Volume XIII · Local fields and reciprocity

Which is a better solution to x² + 1 = 0, the integer 2 or the integer 7?
Their errors are 5 and 50. At the prime 5, the second error vanishes to
twice the depth of the first. Change the prime and the answer can change.

- [Try the lab at 1201](https://giodl73-repo.github.io/TENSOR/which-error-is-smaller.html), work through
  [all ten units](https://giodl73-repo.github.io/TENSOR/reciprocity-book.html) or choose the
  [48-lesson Reciprocity path](https://giodl73-repo.github.io/TENSOR/reciprocity-path.html).
- Learn how to lift a root, find the inertia-fixed part of an action
  and rebuild a local factor. [Compare the Frobenius conventions](https://giodl73-repo.github.io/TENSOR/which-way-does-the-prime-turn.html)
  in gln and openai/math. Test your choice on a cubic extension.
- Work through the [30 Lean labs](proofs/Reciprocity.lean). After solving the
  exercises, compare the [instructor checks](proofs/checks/ReciprocityPractice.lean).
- [Defend a splitting rule at 1300](https://giodl73-repo.github.io/TENSOR/workshop-defense-at-the-harbor.html).
  A finite list of primes is one test. Give an argument that works for
  every unramified prime. The [workshop notes](https://giodl73-repo.github.io/TENSOR/instructor.html#reciprocity-workshops)
  and [four exam sheets with a separate key](https://giodl73-repo.github.io/TENSOR/output/pdf/defend-the-splitting-rule.pdf)
  provide new cases.

## Choose a book

Each book asks what survives a change of description. In the early chapters
you count points, find a pattern and test it on a new curve. By the last
workshop you have to say which part of a global claim the pattern supports
and which part needs a theorem.

TENSOR starts from rings, fields and linear algebra at the level of Artin’s *Algebra*. In [First Class](https://giodl73-repo.github.io/TENSOR/index.html#routes) you count points on a curve, predict a modular coefficient and then use the shared polynomial to predict a new count. For a different starting point, try the [ten placement questions with worked answers](https://giodl73-repo.github.io/TENSOR/instructor.html#diagnostic).

| Book | What you learn to do |
| --- | --- |
| [I · Foundations, 1–100](https://giodl73-repo.github.io/TENSOR/curriculum.html#volume-1) | Read a curve as an equation and a ring, measure precision at a prime, and follow the first examples of Langlands and arithmetic tensor geometry. |
| [II · Problem book, 101–200](https://giodl73-repo.github.io/TENSOR/problem-book.html) | Change a hypothesis or an input. Test a trace, certify a rank, lift a solution, build a shtuka on a line and defend a claim from a paper. |
| [III · Tensor methods, 201–300](https://giodl73-repo.github.io/TENSOR/tensor-methods.html) | Use bases and duals, tensor over rings, compute symmetry types, compare contractions and study approximation and rank geometry. Apply these tools to homology, gluing, arithmetic and the local Langlands dictionary. |
| [IV · Proof book, 301–400](https://giodl73-repo.github.io/TENSOR/proof-book.html) | Prove why a pattern persists. Use prime ideals, universal properties, fibers and gluing to study geometry, then use series, characters and determinants to compare a curve with a modular form. |
| [V · Correspondence book, 401–500](https://giodl73-repo.github.io/TENSOR/correspondence-book.html) | Prove the local match at every odd prime for the running curve. Follow the data through Hecke operators, tensor products and function fields, read the formal reciprocity claim and defend a family of quadratic twists. |
| [VI · Local to global, 501–600](https://giodl73-repo.github.io/TENSOR/local-global-book.html) | Recover the missing factors, determine the conductor and reflection sign, and defend an exact central value for a twist. |
| [VII · Geometry of arithmetic, 601–700](https://giodl73-repo.github.io/TENSOR/geometry-book.html) | Recover a curve from two charts, turn a cover into a trace function and calculate the determinant for a whole family. |
| [VIII · Symmetry and spectra, 701–800](https://giodl73-repo.github.io/TENSOR/spectra-book.html) | Count paths between lattices, recover a Fourier coefficient and decide whether two symmetric-square lifts are cuspidal. |
| [IX · Tensors and geometry, 801–900](https://giodl73-repo.github.io/TENSOR/convolution-book.html) | Resolve a space of lattice choices. Find a generator of the determinant line and test its rank and its value over several places. |
| [X · Research, 901–1000](https://giodl73-repo.github.io/TENSOR/research-book.html) | Combine a curve and a cubic field. Recover a quartic from two modular forms and defend the global transfer. |
| [XI · The Grand Unified Seminar, 1001–1100](https://giodl73-repo.github.io/TENSOR/synthesis-book.html) | Recover a missing sign, test what different tensor measurements preserve and defend a prediction on a hidden curve. |
| [XII · What traces determine, 1101–1200](https://giodl73-repo.github.io/TENSOR/recovery-book.html) | Detect a hidden extension and decide when prime traces determine a representation. |
| [XIII · Local fields and reciprocity, 1201–1300](https://giodl73-repo.github.io/TENSOR/reciprocity-book.html) | Work at a single prime and assemble a splitting rule that accounts for the real place. |

**Picking up after a workshop?** Choose the last lesson you finished for
the next problem and the matching instructor sheets.

[400](docs/returning-readers.md#returning-from-lesson-400) · [500](docs/returning-readers.md#returning-from-lesson-500) · [600](docs/returning-readers.md#returning-from-lesson-600) · [700](docs/returning-readers.md#returning-from-lesson-700) · [800](docs/returning-readers.md#returning-from-lesson-800) · [900](docs/returning-readers.md#returning-from-lesson-900) · [1000](docs/returning-readers.md#returning-from-lesson-1000) · [1100](docs/returning-readers.md#returning-from-lesson-1100) · [1200](docs/returning-readers.md#returning-from-lesson-1200) · [1300](docs/returning-readers.md#returning-from-lesson-1300)

## Prove a local match

[Lesson 301](https://giodl73-repo.github.io/TENSOR/seven-columns.html) starts with a puzzle. Keep the column at zero aside. At seven, each pair of opposite inputs has two dots in total. What happens at five? The [16-lesson proof path](https://giodl73-repo.github.io/TENSOR/proof-path.html) turns that puzzle into an argument for infinitely many primes. On one sheet, pair the inputs to the curve. On another, find the exponents that can occur in a modular form. Put the two answers together in [workshop 400](https://giodl73-repo.github.io/TENSOR/workshop-prove-the-prime-match.html).

For a class, try [ten workshops](https://giodl73-repo.github.io/TENSOR/instructor.html#proof-workshops) or print [Two ways to get zero](output/pdf/two-ways-to-get-zero.pdf). Give the learner the first page, with the fresh prime 47. The second page has the worked key. The argument uses a supplied product identity and proves equality of the two local factors for primes congruent to 3 modulo 4. The [two-branch argument in lesson 428](https://giodl73-repo.github.io/TENSOR/every-good-prime.html) takes up the other odd primes.

## Study tensors first

The [28-lesson tensor path](https://giodl73-repo.github.io/TENSOR/tensor-path.html) crosses the first three books in seven stages. Begin with a price table. Explain why two inputs can become a single linear problem, how to show one product cannot suffice and what changes when the factors have locations. For sustained practice, work through lessons [201–260](https://giodl73-repo.github.io/TENSOR/tensor-methods.html) in order.

Try these six tensor experiments. [Scale the inputs](https://giodl73-repo.github.io/TENSOR/expand-two-inputs.html), [unfold a cube](https://giodl73-repo.github.io/TENSOR/flatten-the-cube.html), [change a basis](https://giodl73-repo.github.io/TENSOR/one-vector-two-lists.html), [compare three kinds of square](https://giodl73-repo.github.io/TENSOR/square-workshop.html), [change the contraction order](https://giodl73-repo.github.io/TENSOR/contract-in-order.html) and [drive the approximation error down](https://giodl73-repo.github.io/TENSOR/no-closest-tensor.html). Each page also gives a fixed example and a worked exercise.

The [instructor guide](https://giodl73-repo.github.io/TENSOR/instructor.html#volume-workshops) suggests three sessions. The [Volume III workshop](https://giodl73-repo.github.io/TENSOR/teach-the-dictionary.html) asks learners to teach a fresh numerical comparison and name the theorem it uses. These tasks prepare students for guided reading. Independent proof work on the research papers still calls for deeper study of the relevant geometry, analysis and representation theory.

See the [teaching roadmap](roadmap.md) for the sequence from primes and zeta zeros to shtukas, Langlands, and arithmetic tensor geometry.

## Teach the illustrated lessons

Ask for a prediction before moving a control. Give a fresh case afterward
so students can show which part of their reasoning transfers.

- Use [Waves in the primes](https://giodl73-repo.github.io/TENSOR/zeta-waves.html) to build a prime-power staircase and add oscillations from zeta zeros.
- Use [Two routes to one Euler factor](https://giodl73-repo.github.io/TENSOR/euler-factor.html) for an interactive point grid, a matching modular coefficient, and a 15-minute teaching plan.
- Open [Where does a shared bit live?](https://giodl73-repo.github.io/TENSOR/shared-bit.html) in a browser. The interactive diagram, coefficient tables, and 20-minute lesson plan are self-contained.
- Use [Frobenius counts by fixing points](https://giodl73-repo.github.io/TENSOR/frobenius.html) to compare orbit diagrams, eigenvalues, and independently enumerated extension-field counts.

## Research reading

[From eight points to a research claim](https://giodl73-repo.github.io/TENSOR/openai-math.html) starts from a count at five. Compare the trace of a power with the symmetric square, then follow two normalizations in gln and openai/math. For a seminar, have one reader follow the [December 30 curve guide](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md) and another find the exact [formal target](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md). The [release notes](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/README.md) distinguish several stages of verification. The exercises ask what the sources say and which inferences the examples justify.

For the next step, read the introductions to OpenAI’s [Arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2) and [Simultaneous adelic comparison and arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf#page=3). Trace how each paper defines a placed tensor, its geometric cost, and the comparison across completions of a number field. Tokuhiro Eto’s [survey](https://arxiv.org/abs/2612.39031) gives a second exposition.

[Lessons 191–200](https://giodl73-repo.github.io/TENSOR/place-the-label.html) lead from one placed label to [an oral defense of a tensor bound](https://giodl73-repo.github.io/TENSOR/research-oral-exam.html). For the Lean dossier, start with the [pinned gln comparator](https://github.com/constantterm/gln/blob/9924a353b/comparator.json) and [read a declaration closely](https://giodl73-repo.github.io/TENSOR/a-declaration-is-a-claim.html). [Lessons 481–490](https://giodl73-repo.github.io/TENSOR/one-name-two-files.html) follow the declarations into the existence, matching and uniqueness fields. [Lessons 599–600](https://giodl73-repo.github.io/TENSOR/a-local-claim-in-the-source.html) test what a cofinite comparison says about missing factors. [Lesson 489](https://giodl73-repo.github.io/TENSOR/a-verdict-has-an-address.html) distinguishes the [dated MIT verification report](https://math.mit.edu/~drew/gln/) from a local build and the separate question of mathematical interpretation. The [optional source check](check_gln_sources.py) compares pinned Git objects, declarations and links. Record compiler and axiom checks separately from reading the source.

## Verify a change

A lesson earns its place by giving the reader a calculation to repeat
and a different case to explain. The [eight-part rubric](lesson-rubric.md)
records the evidence. A changed page needs a new review. A script can catch
a stale scorecard, but it takes a reader to find a misleading explanation.

Run `python -X utf8 check_repository.py` for the offline course checks and the
seminar examples. The standard library is sufficient. For the browser checks,
search cases, source comparisons, PDFs and FOLIO export, follow the
[production instructions](lesson-production.md) and [search plan](docs/search/README.md). See the [acceptance record](ACCEPTANCE.md)
for the exact inputs and results. The scores describe editorial review.
Classroom testing and independent proof review remain open.

[Course history](docs/course-history.md) · [Product plan](PRODUCT_PLAN.md) · [How to contribute](CONTRIBUTING.md) · [Working agreements](PROJECT_INTEGRATION.md) · [Review roles](.roles/ROLE.md)

## License

TENSOR by Gio Della-Libera began in [RADIX](https://github.com/giodl73-repo/RADIX).
The software uses the MIT License. Original course content uses CC BY-NC 4.0.
Commercial use of the content requires separate written permission. External works
and dependencies keep their own terms. See the [scoped license](LICENSE.md).
