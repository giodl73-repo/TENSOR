# TENSOR

[Open the course](https://giodl73-repo.github.io/TENSOR/) · [Download all 1,000 lessons](https://giodl73-repo.github.io/TENSOR/TENSOR-1000.zip) · [Try the seminar](https://giodl73-repo.github.io/TENSOR/docs/proposals/grand-unified-seminar.html)

How can eight points on a curve predict a coefficient in a modular form?
Take the curve y² = x³ − x. It has eight points over both the field of five
elements and the field of seven elements. Over the two quadratic extensions,
the counts are 32 and 64. Work out what changed in
[One curve](https://giodl73-repo.github.io/TENSOR/one-curve.html), [Two routes](https://giodl73-repo.github.io/TENSOR/euler-factor.html) and
[Frobenius](https://giodl73-repo.github.io/TENSOR/frobenius.html).

## Open the course

[Start in your browser](https://giodl73-repo.github.io/TENSOR/) or extract the [offline ZIP](https://giodl73-repo.github.io/TENSOR/TENSOR-1000.zip) and open `TENSOR/index.html`.
From a source checkout, open [index.html](index.html).
The [curriculum](curriculum.html) includes 1,000 illustrated lessons in ten
volumes. Use the [eight study paths](index.html#study-paths) for a shorter
route or search the [1,000 concept cards](index.html#concepts).

For progress shared across guides, serve the checkout from one address.
Run these commands at the repository root with Python 3.12 or later.

    python count_points.py 5 7
    python -m http.server 8858 --bind 127.0.0.1

The first command prints eight points twice, with traces −2 and 0.
The second serves [the course locally](http://127.0.0.1:8858/).
Stop it with Ctrl+C. FOLIO keeps its own record for each route.

To give someone just the course, run `python package_course.py`. Extract
`TENSOR-1000.zip` and open `TENSOR/index.html`. The exercises, guides and
printable exams work offline. External readings need a connection.

## The Grand Unified Seminar

[Try the proposed seminar](https://giodl73-repo.github.io/TENSOR/docs/proposals/grand-unified-seminar.html) or open its [local copy](docs/proposals/grand-unified-seminar.html).
Two curves agree over the quadratic extension at 17. Find a measurement that
separates them. The draft pairs twenty readings with ten proposed meetings,
three on geometry, and a printable oral exam. It is separate from the 1,000
reviewed lessons and the course ZIP.

## Choose a book

TENSOR starts from rings, fields and linear algebra at the level of Artin’s *Algebra*. In [First Class](index.html#routes) you count points on a curve, predict a modular coefficient and then use the shared polynomial to predict a new count. For a different starting point, try the [ten placement questions with worked answers](instructor.html#diagnostic).

| Book | What you learn to do |
| --- | --- |
| [I · Foundations, 1–100](curriculum.html#volume-1) | Read a curve as an equation and a ring, measure precision at a prime, and follow the first examples of Langlands and arithmetic tensor geometry. |
| [II · Problem book, 101–200](problem-book.html) | Change a hypothesis or an input. Test a trace, certify a rank, lift a solution, build a shtuka on a line and defend a claim from a paper. |
| [III · Tensor methods, 201–300](tensor-methods.html) | Use bases and duals, tensor over rings, compute symmetry types, compare contractions and study approximation and rank geometry. Apply these tools to homology, gluing, arithmetic and the local Langlands dictionary. |
| [IV · Proof book, 301–400](proof-book.html) | Prove why a pattern persists. Use prime ideals, universal properties, fibers and gluing to study geometry, then use series, characters and determinants to compare a curve with a modular form. |
| [V · Correspondence book, 401–500](correspondence-book.html) | Prove the local match at every odd prime for the running curve. Follow the data through Hecke operators, tensor products and function fields, read the formal reciprocity claim and defend a family of quadratic twists. |
| [VI · Local to global, 501–600](local-global-book.html) | Recover the missing factors, determine the conductor and reflection sign, and defend an exact central value for a twist. |
| [VII · Geometry of arithmetic, 601–700](geometry-book.html) | Recover a curve from two charts, turn a cover into a trace function and calculate the determinant for a whole family. |
| [VIII · Symmetry and spectra, 701–800](spectra-book.html) | Count paths between lattices, recover a Fourier coefficient and decide whether two symmetric-square lifts are cuspidal. |
| [IX · Tensors and geometry, 801–900](convolution-book.html) | Resolve a space of lattice choices. Find a generator of the determinant line and test its rank and its value over several places. |
| [X · Research, 901–1000](research-book.html) | Combine a curve and a cubic field. Recover a quartic from two modular forms and defend the global transfer. |

## Returning from lesson 900

[Count the new pairs over five](twelve-pairs-over-five.html). Why does the trace −6 in the [second coefficient problem](trace-of-a-square.html) give a term of a degree-four polynomial?

- Follow the [32-lesson Research path](research-path.html) or work through [all ten units](research-book.html). Bring a list of the arithmetic and geometric Frobenius conventions in each source to [workshop 960](workshop-two-dictionaries.html).
- Prove a simple central zero in [973](certify-a-nonzero-slope.html) and establish rank one in [977](the-last-bit-is-fixed-at-five.html). Ask what the shifted comparison in [980](workshop-two-proofs-of-one.html) would need in a formal setting.
- [Return to a familiar question](openai-math.html#return) before using an openai/math paper. Find the curve excluded in [986](a-curve-the-theorem-excludes.html). Use a classical transfer in [998](a-twist-that-cannot-fix-the-output.html) and explain why its continuation result leaves a further claim about zeros unsettled.

Try [workshop 1000](workshop-defend-the-quartic.html) at thirteen. Then use the [teacher prompts](instructor.html#research-workshops) and [Defend the quartic](output/pdf/defend-the-quartic.pdf) at 37 and 41. Print sheets 1–4 for students and reserve sheets 5–8 for marking.

## Returning from lesson 800

[Draw all the intermediate lattices](a-line-of-intermediate-lattices.html) above the scalar return. How can the finite number of paths grow with the field if there is only one alternating summand?

- Take the [32-lesson path](convolution-path.html) or follow the [ten units](convolution-book.html). Keep the finite count beside the complex fiber until [geometric Satake](which-group-receives-the-sheaf.html) identifies the tensor operation.
- In [lesson 845](wedge-a-single-term.html) build a nine-row matrix to rule out a four-term decomposition. In [lesson 894](eight-units-and-a-two.html) use a browser experiment to test how many directions survive when the same matrix appears in a wire calculation at two.
- Work through the [two-error estimate](close-the-two-error-bound.html) and the [common-law comparison](support-and-average.html) from openai/math. In [lesson 899](move-one-leg-off-the-line.html), ask which conclusions do and do not extend to the choices in the [arithmetic tensor curve guide](openai-math.html).

Use the [teaching prompts](instructor.html#convolution-workshops) with [Defend the three legs](output/pdf/defend-the-three-legs.pdf). Hand out sheets 1–4 and keep sheets 5–8 for marking.

## Returning from lesson 700

[Start with the two scales at seven](two-scales-at-seven.html). The missing factor in the family came from one deleted setting. Now imagine receiving a neighbor sum and a central translation in place of a point count. What determines the pair of roots?

- Take the [32-lesson route](spectra-path.html) or work through the [ten units](spectra-book.html). Keep track of whether a matrix is acting on a vertex, an edge or a Fourier coefficient.
- In [lesson 763](a-second-curve-at-level-eleven.html) compare the coefficients of a named modular form with a new curve. In [lesson 778](correct-the-diagonal-series.html) decide whether squaring coefficients gives a tensor product.
- In [unit 79](spectra-book.html#unit-79) compare the pinned orbit and subset formulas with the actual action. In [workshop 800](workshop-defend-the-spectrum.html) test what one local match tells you about two global lifts.

Use the [ten teaching prompts](instructor.html#spectra-workshops) before trying [Defend the spectrum](output/pdf/defend-the-spectrum.pdf) at thirty-one. Give out sheets 1–4 and reserve sheets 5–8 for marking.

## Returning from lesson 600

[Begin at 601](where-x-stops-working.html). On y² = x³ − x, infinity supplied the eighth point over five. On y² = 2x⁴ + 1 the same shortcut fails. Write a second chart and decide how many points appear over five and over 25.

- Take the [32-lesson route](geometry-path.html) or read [all ten units](geometry-book.html). Keep the equations of the curve, the line of inputs and the line of parameters on separate pages.
- In [652–655](a-class-at-all-levels.html) compare the reduction maps and a product calculation with the pinned `gln` source. In [unit 66](geometry-book.html#unit-66) identify which theorem a proposed matrix still needs.
- In [lesson 695](remove-the-determinant-line.html) change the field and the operation. Predict which sum will stay at −3 before using the controls. In [workshop 700](workshop-delete-a-setting.html) remove one smooth setting and find the extra factor.

Use the [ten instructor prompts](instructor.html#geometry-workshops) and print [Defend the family](output/pdf/defend-the-family.pdf). Give students pages 1–4 and reserve pages 5–8 for the key. The [roadmap](roadmap.md#ten-volumes-and-the-question-that-joins-them) connects the geometry to the question of which two eigenvalues to compare.

## Returning from lesson 500

[Start at 501](two-zeros-two-fibers.html). On y² = x³ − 25x the count gives the same subtraction at five and seven. Try writing the two local denominators before you check the derivatives. Which one has a quadratic term?

- Follow the [32-lesson path](local-global-path.html) or work through [all ten units](local-global-book.html). Compare the reduction, the action on inertia and the Euler factor. Track the minus sign from the Fricke eigenvalue to the reflection of the Mellin integral.
- In [lesson 597](an-even-zero-at-forty-one.html), vary the cutoff for a count of triples. Try changing 41 to 17. Explain how the two curves can have the same reflection sign when only one central value vanishes.
- In [lesson 599](a-local-claim-in-the-source.html), compare the exact local calculation with the quantifier in the pinned `gln` definition. Decide what a change at one omitted prime could affect.

The [instructor guide](instructor.html#local-global-workshops) has ten workshops. Print [Defend the center](output/pdf/defend-the-center.pdf) pages 1–4 for students and reserve pages 5–8 for the worked key. Use the new case at 19 before consulting the key. The [roadmap](roadmap.md#ten-volumes-and-the-question-that-joins-them) shows how this question returns in the final book.

## Returning from lesson 400

Start at [lesson 401](five-breaks-the-pair.html). At five the columns above 2 and −2 contain **four** points together. Find the symmetry that explains why, then use it to choose the sign of a nonzero trace. The [32-lesson Langlands path](langlands-path.html) selects eight stages from the book. Work through all ten units for the intermediate proofs.

- [Workshop 430](workshop-all-odd-primes.html) combines the two prime classes. On the curve side a Jacobi sum supplies a lattice point of norm p. On the form side two theta identities expand the supplied eta product. The signs agree.
- [Workshop 440](workshop-the-hecke-operator.html) asks why a Hecke coefficient, a sphere sum and a trace of a power can all come from the same local data yet have different values.
- [Workshop 480](workshop-two-local-questions.html) compares the prime losses of a matrix and the geometric cost of sharing an index. [Workshop 490](workshop-read-a-formal-match.html) asks what matching means in the pinned Lean statements.
- [Workshop 500](workshop-a-family-of-matches.html) changes the curve and the form. For positive odd squarefree m it compares the local factors outside the primes dividing 2m. The transformation argument gives a level that works. Minimal level and excluded local factors require more information.

Use the [ten Volume V workshops](instructor.html#correspondence-workshops) for assessment. Print [Defend the twist](output/pdf/defend-the-twist.pdf) and keep the key on page two separate. Students work at 61 with twisting parameter 21.

## Prove a local match

[Lesson 301](seven-columns.html) starts with a puzzle. Keep the column at zero aside. At seven, each pair of opposite inputs has two dots in total. What happens at five? The [16-lesson proof path](proof-path.html) turns that puzzle into an argument for infinitely many primes. On one sheet, pair the inputs to the curve. On another, find the exponents that can occur in a modular form. Put the two answers together in [workshop 400](workshop-prove-the-prime-match.html).

For a class, try [ten workshops](instructor.html#proof-workshops) or print [Two ways to get zero](output/pdf/two-ways-to-get-zero.pdf). Give the learner the first page, with the fresh prime 47. The second page has the worked key. The argument uses a supplied product identity and proves equality of the two local factors for primes congruent to 3 modulo 4. The [two-branch argument in lesson 428](every-good-prime.html) takes up the other odd primes.

## Study tensors first

The [28-lesson tensor path](tensor-path.html) crosses the first three books in seven stages. Begin with a price table. Explain why two inputs can become a single linear problem, how to show one product cannot suffice and what changes when the factors have locations. For sustained practice, work through lessons [201–260](tensor-methods.html) in order.

Try these six tensor experiments. [Scale the inputs](expand-two-inputs.html), [unfold a cube](flatten-the-cube.html), [change a basis](one-vector-two-lists.html), [compare three kinds of square](square-workshop.html), [change the contraction order](contract-in-order.html) and [drive the approximation error down](no-closest-tensor.html). Each page also gives a fixed example and a worked exercise.

The [instructor guide](instructor.html#volume-workshops) suggests three sessions. The [Volume III workshop](teach-the-dictionary.html) asks learners to teach a fresh numerical comparison and name the theorem it uses. These tasks prepare students for guided reading. Independent proof work on the research papers still calls for deeper study of the relevant geometry, analysis and representation theory.

See the [teaching roadmap](roadmap.md) for the sequence from primes and zeta zeros to shtukas, Langlands, and arithmetic tensor geometry.

## Run the example

From the TENSOR root, run `python count_points.py 5 7` with Python 3. The program prints 8 points and trace −2 at 5, and 8 points and trace 0 at 7. Run it with `2` to see why this model requires an odd prime, then return to the original command.

## Teach the illustrated lessons

Open [Waves in the primes](zeta-waves.html) to build a prime-power staircase and add oscillations from zeta zeros.

Open [Two routes to one Euler factor](euler-factor.html) for an interactive point grid, a matching modular coefficient, and a 15-minute teaching plan.

Open [Where does a shared bit live?](shared-bit.html) in a browser. The interactive diagram, coefficient tables, and 20-minute lesson plan are self-contained.

Open [Frobenius counts by fixing points](frobenius.html) to compare orbit diagrams, eigenvalues, and independently enumerated extension-field counts.

## Research reading

[From eight points to a research claim](openai-math.html) starts from a count at five. Compare the trace of a power with the symmetric square, then follow two normalizations in gln and openai/math. For a seminar, have one reader follow the [December 30 curve guide](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md) and another find the exact [formal target](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md). The [release notes](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/README.md) distinguish several stages of verification. The exercises ask what the sources say and which inferences the examples justify.

For the next step, read the introductions to OpenAI’s [Arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2) and [Simultaneous adelic comparison and arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf#page=3). Trace how each paper defines a placed tensor, its geometric cost, and the comparison across completions of a number field. Tokuhiro Eto’s [survey](https://arxiv.org/abs/2612.39031) gives a second exposition.

[Lessons 191–200](place-the-label.html) lead from one placed label to [an oral defense of a tensor bound](research-oral-exam.html). For the Lean dossier, start with the [pinned gln comparator](https://github.com/constantterm/gln/blob/9924a353b/comparator.json) and [read a declaration closely](a-declaration-is-a-claim.html). [Lessons 481–490](one-name-two-files.html) follow the declarations into the existence, matching and uniqueness fields. [Lessons 599–600](a-local-claim-in-the-source.html) test what a cofinite comparison says about missing factors. [Lesson 489](a-verdict-has-an-address.html) distinguishes the [dated MIT verification report](https://math.mit.edu/~drew/gln/) from a local build and the separate question of mathematical interpretation. The [optional source check](check_gln_sources.py) compares pinned Git objects, declarations and links. Record compiler and axiom checks separately from reading the source.

## Verify a change

Run `python -X utf8 check_repository.py` for the offline course checks and the
seminar examples. The standard library is sufficient. For the browser checks,
source comparisons, PDFs and FOLIO export, follow the
[production instructions](lesson-production.md). See the [acceptance record](ACCEPTANCE.md)
for the exact inputs and results. The scores describe editorial review.
Classroom testing and independent proof review remain open.

[Course history](docs/course-history.md) · [Product plan](PRODUCT_PLAN.md) · [How to contribute](CONTRIBUTING.md) · [Working agreements](PROJECT_INTEGRATION.md) · [Review roles](.roles/ROLE.md)

## License

TENSOR by Gio Della-Libera began in [RADIX](https://github.com/giodl73-repo/RADIX).
The software uses the MIT License. Original course content uses CC BY-NC 4.0.
Commercial use of the content requires separate written permission. External works
and dependencies keep their own terms. See the [scoped license](LICENSE.md).
