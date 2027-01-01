# TENSOR teaching roadmap

**How can the same arithmetic information appear as point counts, eigenvalues, Fourier coefficients, or zeros?** Start with rings, fields, and linear algebra at Artin’s level. Give every new object a small example before naming its general form.

~~~mermaid
flowchart TD
    A["Artin-level algebra"]
    A --> B["Prime powers and the Euler product"]
    B --> C["Zeta zeros and oscillations"]
    A --> D["One curve over several fields"]
    C --> E["Frobenius and zeta functions over finite fields"]
    D --> E
    E --> F["Elliptic curves, modular forms, and L-functions"]
    F --> G["Automorphic and Galois representations"]
    E --> H["Curves over finite fields and their function fields"]
    G --> I["Hecke modifications, shtukas, and function-field Langlands"]
    H --> I
    I --> J["Geometric Langlands and the Hitchin system"]
    A --> K["Tensor products and placed shared indices"]
    F --> L["Tensor products of representations and local factors"]
    K --> L
    K --> P["Duals, base change, symmetry and exterior powers"]
    P --> Q["Networks, approximation and rank geometry"]
    P --> R["Kernels, homology and gluing"]
    R --> I
    L --> S["Teach a local comparison"]
    S --> T["Prove the match for primes congruent to 3 modulo 4"]
    D --> U["Pair opposite inputs"]
    U --> T
    B --> V["Track allowed exponents in a product"]
    V --> T
    Q --> M
    K --> M["Arithmetic tensor geometry and adelic comparison"]
    H --> M
    G --> N["gln claim dossier"]
    M --> O["Preprint claim dossier"]
    D --> W["Find the signed odd coordinate of a Jacobi sum"]
    F --> X["Expand the eta product in theta series"]
    W --> Y["Match every odd Euler factor for this curve"]
    X --> Y
    T --> Y
    Y --> Z["Compare the Hecke action and Frobenius"]
    Z --> AA["Prove a family of good-prime twist identities"]
    N --> AB["Identify what a formal match requires"]
    AA --> AB
    H --> AC["Count closed orbits on a curve"]
    G --> AD["Match a cubic field with a weight-one form"]
    Y --> AE["Derive one quartic by two routes"]
    AC --> AE
    AD --> AE
    AE --> AF["Defend the transfer and test its scope"]
    AB --> AF
    O --> AF
~~~

## The unifying theory

**Langlands is the organizing theory for the arithmetic and symmetry story.** Its central move is to compare representations from arithmetic with representations from harmonic analysis. At good places, the correspondence predicts that the two give the same local spectral data. In cases where the correspondence is known, that agreement lets a result on one side inform the other.

Our running example makes this concrete. At the prime 5 the curve gives eight points, so its Frobenius trace is −2. The associated modular form also has coefficient −2 at q⁵. With determinant 5 the local Euler polynomial is 1 + 2T + 5T². Students can reconstruct this polynomial from the curve count and compare it with the one from the modular form. That is the pattern to carry forward.

| Thread | What it contributes to the story |
| --- | --- |
| Euler products and zeta zeros | Assemble data from individual primes into a global function. The explicit formula reads oscillations in prime-power counts from the zeros of that function. This is the model for asking spectral questions about wider families of L-functions. |
| Curves, Frobenius, and modular forms | Provide a worked case in which point counts and Fourier coefficients yield the same local factor. |
| Shtukas | Provide geometric spaces whose cohomology helps realize the correspondence over function fields. |
| Geometric Langlands and Hitchin systems | Give the roadmap a geometric branch organized around Hecke operations, bundles, local systems, and, in the Hitchin system, spectral curves and Lagrangian fibers. |
| Arithmetic tensor geometry | Supplies a separate local-to-global research program. Its examples compare geometric and arithmetic measurements on placed tensors. A connection to a particular Langlands or L-function claim needs a precise statement and evidence. |

The course’s recurring question is **what data can travel between two descriptions, and what theorem justifies the trip?** The modularity example answers it through agreement of local factors. The explicit formula answers it through an identity linking zeros and prime powers. Keeping those mechanisms visible makes the unity something students can demonstrate.

<a name="twelve-volumes-and-the-question-that-joins-them"></a>

## The question that joins the volumes

The [curriculum](curriculum.html) contains 1,300 lessons. Each has an [editorial review](lesson-rubric.md). Judge the sequence by what readers can do with unfamiliar data. Use the cumulative tasks below to find where they need more argument or practice.

| Volume | Starting question | Cumulative task |
| --- | --- | --- |
| I · Foundations, 1–100 | Why do a point count and a coefficient give the same polynomial? | Build both sides at a small prime and predict the count over a larger field. |
| II · Problems, 101–200 | Which hypotheses matter when an example changes? | Choose a counterexample and repair the failed claim. |
| III · Tensor methods, 201–300 | What does a tensor remember when its coordinates change? | Defend a rank or approximation claim and explain its dependence on the allowed operations. |
| IV · Proofs, 301–400 | Why do two independent calculations vanish infinitely often? | Give the two arguments at a fresh prime and locate the step that fails at five. |
| V · Correspondence, 401–500 | Can we account for every good prime in a family? | Supply the sign, twist both objects, and compare a good-prime identity with the formal matching condition. |
| VI · Local to global, 501–600 | What happens at the places that the last proof set aside? | Analyze a twist at good and bad primes, build its completed L-function, derive the reflection sign and audit a central value. |
| VII · Geometry of arithmetic, 601–700 | Why does a point count contain an alternating trace? | Reconstruct a curve from affine charts, follow a sheaf and recover a count from the Frobenius action in each degree. |
| VIII · Symmetry and spectra, 701–800 | Where can the two sets of eigenvalues live? | Work through a local representation and a global automorphic example. Check the normalization and identify the theorem needed for a proposed transfer. |
| IX · Tensors and geometry, 801–900 | Which features survive changes of basis, position or place? | Defend a rank obstruction, test a comparison of local losses and follow a geometric Hecke operation. State the separate hypotheses of each argument. |
| X · Research, 901–1000 | How would you verify a claim that joins several languages? | Recover a quartic from counts and modular forms, prove cuspidality using classical results and account for the extra assumptions of a research claim. |
| XI · Grand Unified Seminar, 1001–1100 | Which observation could distinguish two claims that agree on the data you have? | Diagnose a lost sign, design independent probes and defend a forecast on a hidden curve. |
| XII · What traces determine, 1101–1200 | When can even a complete trace record fail? | Distinguish a shear from the identity, recover a finite complex action from its character and state which part survives a change of field. |
| XIII · Local fields and reciprocity, 1201–1300 | Why can a rule about ordinary primes need a sign at infinity? | Lift roots, recover bad local factors and defend a global splitting rule with the correct modulus. |

Take two routes through the later volumes. Follow the original curve from the count at five to a representation and its L-function. Follow a shared index from a rank test to a placed tensor and a comparison across completions. At each meeting point give the actual operation, its input and the precise conclusion it supports. In particular, distinguish tensoring representations from placing tensor legs in a metric space.

### How to decide that a volume is ready

- Start at an unresolved question from the previous hundred. Keep a short route for a returning reader and a full sequence for someone working through the proofs.
- Give each unit a ten-lesson argument and a scored workshop. Finish the volume with a cumulative examination on fresh data. Ask for a calculation, a justification and a boundary case. Use the teacher key only after recording a prediction.
- Use the [eight dimensions](lesson-rubric.md) and [six review perspectives](.roles/ROLE.md) for each new lesson. Aim for a volume mean of 29/32. Preserve the page minimum of 24, the two required 3s and the blocker rule. Record the weakest pages and the specific learner checks they need.
- Refine the [1,300 concept cards](index.html#concepts) in response to reader questions. Give each card a definition, an example and a way back to the calculation. Check navigation on a phone, without scripts, on paper and in the reading editions.
- Keep supplied theorems, student derivations, finite tests, formal source inspection and actual proof checks distinct. Preserve the [validation record](ACCEPTANCE.md) and make a local checkpoint before starting the next hundred.

## The core sequence

| Lesson | What students do | Graphic to build | What they can explain afterward |
| --- | --- | --- | --- |
| 1. From primes to an Euler product | Expand the finite product for primes 2, 3, and 5. Say which integers occur and why each occurs once. Introduce the infinite product for ζ(s) where Re(s) > 1. | A factorization tree that highlights the term selected from each geometric series. | How unique factorization relates a sum over integers to a product over primes. |
| 2. What zeta zeros have to do with primes | Plot the staircase ψ(x) − x and compare it with a curve built from a few conjugate pairs of zeros. Use log x on the horizontal axis and label where the sum is truncated and where the staircase jumps. | [Interactive plot](zeta-waves.html) showing the staircase residual and successive sums over zero pairs. | Why the zeros encode oscillations in weighted prime-power counts. |
| 3. One curve over several fields | Evaluate the coordinate ring at a point, change the field, and count points modulo 5 and 7. [Worked lesson](one-curve.html) | Three views of the same equation, with the integral model at the junction. | How a polynomial equation becomes a ring, then yields points over several fields. |
| 4. Frobenius as a counting machine | Treat the points over a finite extension as fixed points of a power of Frobenius. Use the two roots of T² − aₚT + p to compute the point count over the quadratic extension. Introduce the zeta function of the curve as a generating function for all extension counts. | [Interactive orbit and eigenvalue diagrams](frobenius.html), with the root magnitudes marked. | How eigenvalues encode a sequence of point counts, and why this gives a useful finite-field analogue of the zeta-zero story. |
| 5. From elliptic curves to modular forms | Match a₅ and a₇ from the curve with coefficients of its modular form. Form the Euler factor from the shared local polynomial. Then meet modular forms as functions transforming under a group action. | [Two interactive routes](euler-factor.html), joined at the common local factor. | What modularity matches, and how local factors provide a common language. |
| 6. The Langlands dictionary | Work a matrix example of a representation. Compare Frobenius conjugacy data and Hecke eigenvalues at an unramified place. Meet completions and adeles as a way to keep track of places together. | A two-sided diagram matching one local polynomial at a time. | The distinction between Galois and automorphic representations and what a correspondence preserves. |
| 7. From integers to functions on a curve | Compare primes of the integers with closed points of a curve over a finite field, using irreducible polynomials as the affine-line example. Work with one local parameter and a lattice over its power-series ring. | A side-by-side place map and a zoom into a single closed point. | Why the function-field setting gives arithmetic an actual base curve on which geometry can happen. |
| 8. Hecke modifications and shtukas | Replace the lattice k[[t]] with t k[[t]] inside k((t)). Observe that they agree after inverting t. Then draw the move from a bundle to its Frobenius pullback through modifications at marked points, called legs. | A bundle strip with marked points and a separate Frobenius arrow. | What a local modification changes, what shtuka data adds, and why cohomology of spaces of shtukas enters proofs over function fields. |
| 9. Geometric Langlands and Lagrangian fibers | Read a two-by-two matrix’s characteristic polynomial as a first model for a Higgs field’s spectral curve. Explain where the Hitchin map sends a Higgs bundle. Introduce the idea of a half-dimensional fiber on which the symplectic form vanishes. | A base with several fibers and a second panel showing the sheets of a spectral curve. | How Lagrangians enter through a symplectic integrable system, and how this geometric question differs from counting primes. |

## Two places where “waves” and “spectra” mean something precise

The prime-power staircase is ψ(x) = Σ log p over pᵏ ≤ x, with p prime and k ≥ 1. In Riemann’s explicit formula a nontrivial zero ρ contributes a term proportional to x^ρ/ρ. For ρ = β + iγ, the factor x^ρ equals x^β exp(iγ log x). Pairing conjugate zeros gives real oscillations, with angular frequency γ in log x. The full formula includes the main term, other corrections, and a specified summation convention. A finite plot is a demonstration of where the oscillations come from. [Explicit formula and numerical context](https://maths-people.anu.edu.au/brent/pd/Brent-CARMA21.pdf#page=29)

The natural numbers enter ζ(s) as terms n⁻ˢ. The Euler product reorganizes those terms by primes. The zeros are complex inputs where the continued function vanishes, and their relation to primes runs through the explicit formula. A later discussion can introduce Hilbert–Pólya as the idea of looking for a self-adjoint operator whose eigenvalues would supply the ordinates of the zeros, with its status made explicit.

## Arithmetic precision

[Jet filtrations for integers](integer-jets.html) shows how the ideals pⁿℤ measure congruence, how lifting a polynomial solution adds one digit, and how this differs from the local, weight, and jet-level filtrations in gln.

## Two routes to the research

| Route | Starting exercise | Research endpoint |
| --- | --- | --- |
| **Tensors and arithmetic tensor geometry** | Begin with [Where does a shared bit live?](shared-bit.html). Compare scalar extension, tensor products of representations, and the paper’s placed tensors in separate worked examples. After teaching completions, compare real size with divisibility by a power of a prime. | Read §1.1 of the December preprint, then follow its passage from weighted wire length to simultaneous approximations. Write a claim record that identifies the hypotheses, the conclusion, and the parts we have independently checked. |
| **Langlands and the Lean repository** | Start from the shared good-prime Euler factor and the finite-field/function-field distinction. Use the [pinned comparator](https://github.com/constantterm/gln/blob/9924a353b/comparator.json) to select one exact Lean declaration. | Compare the formal statement to a literature statement. Trace hypotheses and transitive axioms, and record what the pinned toolchain actually checks. Keep separate evidence for results over function fields, results over number fields, and claims in the December papers. |

### References for the advanced lessons

- Vincent Lafforgue gives the role of shtukas and the theorem scope over function fields, including Drinfeld for GL₂ and Laurent Lafforgue for GLₙ. [ICM survey](https://arxiv.org/abs/1803.03791)
- Scholze’s lectures introduce shtuka data and the local lattice model. [Lecture notes](https://math.bu.edu/people/jsweinst/Math274/ScholzeLectures.pdf#page=5)
- Pavel Etingof’s Hitchin-system notes give the precise generic Lagrangian-fibration statement. [Section 6](https://www.bimsa.cn/bmpsw/pdfs/Courses/Etingof/hitchinlectures.pdf#page=26)
- Start [the arithmetic tensor curve reading](openai-math.html#curve) with the point-count identity. The [guide](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.pdf#page=2) moves to number fields. Compare [Paper VIII](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/VIII/paper.pdf#page=3) with the [transfer target](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/LanglandsFunctoriality.lean#L36-L48). Identify the global output list before the place variable.
- The two December preprints introduce the placed-tensor cost and the adelic comparison problem. [Arithmetic tensor geometry](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf#page=2) · [Simultaneous adelic comparison](https://raw.githubusercontent.com/openai/math/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf#page=3)

**Illustrated lesson.** [Waves in the primes](zeta-waves.html) builds the staircase directly from prime powers and lets students add conjugate pairs of zeros.

## How to teach the thirteen volumes

The [complete curriculum](curriculum.html) contains 130 ten-lesson units. Start with the [ten placement questions](instructor.html#diagnostic) or teach the [three-session sequence](instructor.html#volume-workshops). The [28-lesson tensor path](tensor-path.html) uses selected lessons from the first three volumes. The [proof path](proof-path.html) picks up the last question from Volume III and develops it in four stages. The [Langlands path](langlands-path.html) uses eight more stages to follow a local polynomial through the correspondence book. The [local to global path](local-global-path.html) takes the omitted primes to the center of a completed L-function. The [geometry path](geometry-path.html) reconstructs the spaces on which the returns act. The [spectra path](spectra-path.html) reads the same eigenvalues in an operator on a space of functions. The [tensors and geometry path](convolution-path.html) follows the geometric operation to the rank and placement of an alternating array. The [Research path](research-path.html) combines the two modular matches in a quartic and compares the outcome with the cited statements. The [Synthesis path](synthesis-path.html) asks which new observation could distinguish two explanations of the same data. The [Recovery path](recovery-path.html) asks which assumptions make those observations conclusive. The [Reciprocity path](reciprocity-path.html) reconstructs a global comparison one prime at a time. Each stop has an explanation to give and a reference back to the full unit.

| Starting question | Foundations | Problem book | Tensor methods | Evidence of understanding |
| --- | --- | --- | --- | --- |
| Why is a price table a tensor problem? | [91 · Read a slice](tensor-slices.html) | [111 · Scale the inputs](expand-two-inputs.html) and [112 · Linearize](linearize-the-table.html) | [204 · Map or form?](map-or-form.html) | Change basis and explain what stays fixed. Show why one table needs two products. |
| Can two terms be arbitrarily close without being enough? | [93 · Apply a map](tensor-maps.html) | [118 · Certify a rank](rank-three-from-two-slices.html) | [248 · Shrink the error](no-closest-tensor.html) and [256 · Take a tangent](secant-to-tangent.html) | Give the exact rank and explain why the infimum error can still be zero. |
| Which information disappears when we change rings? | [23 · Extend scalars](extension-of-scalars.html) and [53 · Take jets](integer-jets.html) | [122 · A double point](nilpotent-at-zero.html) and [140 · Compare jets](jet-diagnostic.html) | [219 · Lose an injection](flatness-test.html) and [269 · Find the kernel](tor-finds-the-kernel.html) | State the ring and the map before deciding what survives. |
| Can local descriptions come from one object? | [75 · Glue a bundle](bundle-gluing.html) | [179 · Build a shtuka](two-leg-shtuka.html) | [274 · Detect a cycle](edge-data-no-potential.html) and [280 · Test consistency](local-global-workshop.html) | Identify the compatibility condition in each model and explain the extra role of Frobenius. |
| Why can two different squares give different traces? | [47 · Compare local factors](euler-factor.html) | [105 · Square an action](trace-of-a-square.html) | [230 · Sort the mixed terms](square-workshop.html) and [300 · Teach the match](teach-the-dictionary.html) | Recover the count over the quadratic extension and distinguish it from a coefficient in the reciprocal series. |
| What has a paper actually established? | [94 · Price a wire](wire-product-cost.html) | [200 · Defend a bound](research-oral-exam.html) | [298 · Local versus global](local-rule-global-question.html) and [299 · Audit a declaration](a-declaration-is-a-claim.html) | Separate a construction, a lower bound, an observed match and a verified proof. Give the hypotheses for the claim you use. |

Read [Volume I](curriculum.html#volume-1) for vocabulary and orientation. In [Volume II](problem-book.html), hide the comparison, change an input and defend the result. In [Volume III](tensor-methods.html), spend lessons 201–260 on tensor methods and 261–300 on their connections to homology, gluing, reciprocity and local parameters. Use the [review](curriculum-review.md) and [score gate](lesson-production.md) when revising a lesson.

## From a calculation to a proof

[Volume IV](proof-book.html) starts with a result the reader already knows from counting. At seven, the elliptic curve and the modular form both give zero. What could a student say to a skeptic who thinks that was luck? The [16-lesson proof path](proof-path.html) goes straight to an argument. The full sequence takes several detours to practice the same habits in other fields.

| Lessons | Question to put to the class | What to listen for |
| --- | --- | --- |
| [301–310 · Proof by pairing](seven-columns.html) | Why can the same pairing work at seven and fail at five? | The reader separates the rule pairing the inputs from the rule fixing each pair’s total. |
| [311–320 · Commutative algebra](prime-ideal-test.html) | How can a point fail to be closed? | The quotient by a prime is a domain. A larger proper ideal obstructs maximality. |
| [321–330 · Universal properties](arrows-have-types.html) | Can two different lists of coordinates encode the same map? | Check both existence and uniqueness of a factorization. Try [reconstructing a map from a tensor](maps-as-tensors-workshop.html). |
| [331–340 · Affine geometry](pull-a-prime-back.html) | When two roots collide, what does a list of points lose? | Give the tensor product over the base and compare vector space dimension with the number of distinct roots. |
| [341–350 · Gluing](a-map-that-forgets.html) | Why can each chart look fine while a global repair fails? | Write down the overlap equation and find the term the allowed corrections cannot remove. |
| [351–360 · Series](the-last-missing-term.html) | How much of an infinite calculation do we need? | Give a cutoff for an exact coefficient and a tail bound for a numerical estimate. |
| [361–370 · Quadratic characters](count-the-square-columns.html) | Why does an odd cubic help in counting points? | Pair opposite inputs, account for zeros and identify exactly where the sign of −1 enters. |
| [371–380 · Finite representations](average-one-orbit.html) | Where does the sign representation occur? | Locate a line in a tensor square, compute the action and explain the role of symmetry. |
| [381–390 · Determinants](compress-a-matrix-square.html) | Which sequence is the local polynomial predicting? | Distinguish the trace of a power from a coefficient of the reciprocal polynomial. |
| [391–400 · Arithmetic geometry](why-the-primes-keep-coming.html) | Why do the two local factors agree for every prime congruent to 3 modulo 4? | Prove each vanishing independently, identify the supplied newform identity and explain why five does not refute the match. |

Use the [teaching notes](instructor.html#proof-workshops) for each unit. Have a learner try [workshop 400](workshop-prove-the-prime-match.html) at 43, then hand out [page one of the printable workshop](output/pdf/two-ways-to-get-zero.pdf) at 47. Hold back page two until they have explained the count and the product separately. A learner who gets both numbers right should also be able to say why this proof leaves the other odd primes untreated.

## From matching numbers to a correspondence

[Volume V](correspondence-book.html) returns to the prime five. A reader who remembers the two zeros at seven can diagnose why the old proof fails. Ask for two independent calculations at a prime where the answer is nonzero. The distinction between **the same local data** and **the theorem that relates the objects** should survive all ten workshops.

| Lessons | Question to put to the class | What to listen for |
| --- | --- | --- |
| [401–410 · The missing sign](five-breaks-the-pair.html) | Why would a count of 36 points be impossible at 29? | The eight exceptional points and the orbits of four inputs have different explanations. The residue chooses a sign only after the magnitude is known. |
| [411–420 · Character sums](a-character-with-four-values.html) | How can a point on a circle know a curve count? | The sum over square fibers gives the real part. The product of Gauss sums gives the norm and requires a nontrivial product character. |
| [421–430 · The modular form](price-a-power-of-q.html) | What forces both sheets to give the same sign? | Two cited theta identities supply the form expansion. Compare parity with the count modulo eight. Use exponent support for the other prime class. |
| [431–440 · Hecke eigenvalues](average-the-translates.html) | Where do 23, 22 and 10 all come from at 13? | Subtract p, p+1 or 2p from the squared eigenvalue. Give the coefficient, the distance-two sphere sum and the power trace in order. |
| [441–450 · Tensor operations](read-the-two-roots.html) | What can disappear if one keeps only the Euler factor? | Multiply inertia signs together and add monodromy on the two slots before taking invariants and kernels. Give an example of a lost direction. |
| [451–460 · Closed points](signs-on-closed-points.html) | Can all extension counts recover a sign at a named place? | Compute the contributions from repeated orbits. Compare two marked covers at seven whose counts agree at every degree. |
| [461–470 · Hecke modifications](how-many-lines-become-one.html) | What does a Frobenius return demand beyond a neighbor? | Give the modification with its multiplicity, a closing isomorphism for a shtuka and the hypotheses of the function-field theorem. |
| [471–480 · Placed tensors](the-prime-inside-a-matrix.html) | Can choosing a favorable place for each example prove the simultaneous bound? | State when the laws are chosen. Separate natural-log losses from base-two wire cost and check all three limiting conditions for the latter. |
| [481–490 · Reading gln](one-name-two-files.html) | What is quantified once, and what is required at almost every place? | Find the local-data premise, the single common family of multisets and the lift inverse. Keep formal checking and mathematical interpretation separate. |
| [491–500 · Quadratic twists](change-x-before-counting.html) | Why do the curve and the form change by the same sign for every admissible prime? | Use a substitution, Gauss sum reciprocity, a Fourier translation and a cusp calculation. Explain exactly which local factors the proof determines. |

Use the [instructor notes](instructor.html#correspondence-workshops) to choose a fresh case. On the [Volume V worksheet](output/pdf/defend-the-twist.pdf), each student computes one row independently. Ask the pair to exchange sheets, predict the count over the quadratic extension and identify a claim that still needs a theorem.

## From a missing factor to a central value

In [Volume VI](local-global-book.html) return to the factors omitted in the family at 500. Keep two ledgers. One records point counts, dimensions fixed by inertia and conductor costs. The other records coefficients, translations and integrals of the modular form. Mark every step that uses a theorem to pass between them. Use the [short path](local-global-path.html) for a seminar and the [instructor guide](instructor.html#local-global-workshops) for a second example in each unit.

| Start | Question to carry forward | Evidence to ask for |
| --- | --- | --- |
| [501–510 · Reduction](two-zeros-two-fibers.html) | When does a zero trace retain a quadratic term? | Detect a cusp, a split node and a nonsplit node. Compare counts after passing to a quadratic field. |
| [511–520 · Conductor](three-integers-one-curve.html) | How much bad reduction is there? | Distinguish an equation discriminant, a minimal discriminant and a conductor. Explain why an oldform can live at a larger level. |
| [521–530 · Local fields](a-fraction-in-a-ball.html) | Where does a sign change ramification? | Build a lift, identify a unit square class, and check the dyadic case separately. |
| [531–540 · Inertia](a-compatible-tower.html) | What is lost at the bad primes? | Compute fixed dimensions and the wild contribution. Use the supplied base data explicitly. |
| [541–550 · All coefficients](disappearing-subsequences.html) | When can one multiply the local comparisons? | Invert a factor, remove forbidden indices, and justify the passage to a convergent product. |
| [551–560 · Adeles](denominators-on-the-move.html) | How are the places coordinated? | Distinguish componentwise convergence from the restricted product topology. Track a rational scale across places. |
| [561–570 · Fourier transform](all-shells-the-same-size.html) | Which measures turn a shell into a factor? | Check volumes, a local Fourier transform and the effect of exchanging scales. |
| [571–580 · Mellin transform](one-fourier-term-at-a-time.html) | Why is the center at one? | Supply the gamma factor, prove decay after reflection and split the integral. |
| [581–590 · Reflection](cancel-a-composite-frequency.html) | Where does the sign come from? | Pair translates by a matrix identity. Distinguish the two signs in weight two and bound a truncation error. |
| [591–600 · Central value](the-central-exponential-sum.html) | What would prove an exact zero? | Use a certified interval and Tunnell’s finite count on different cases. Identify what the cofinite comparison leaves open. |

For the [cumulative exam](output/pdf/defend-the-center.pdf), record a prediction before computing a single Euler polynomial. Require a calculation that could have overturned it. Leave the question of why point counts are alternating traces for the next volume.

## From the missing chart to a family of curves

In [Volume VII](geometry-book.html), start with the completion of y² = x³ − x. Require a reader to write the actual map between the two charts before computing a cohomology class. Introduce the characteristic-p calculation and the ℓ-adic calculation separately. The first recovers a residue. The second uses comparison and trace theorems to account for an integer count.

| Unit | Question for the group | What the reader carries forward |
| --- | --- | --- |
| [601–610 · Two charts](where-x-stops-working.html) | How can infinity contribute zero, one or two? | A gluing map, the ramification index and the geometric labels with their return action. |
| [611–620 · Overlap](split-functions-by-the-height.html) | Which Laurent terms survive chart corrections? | An explicit quotient basis with two independent measurements in genus two. |
| [621–630 · Hasse–Witt](a-power-that-respects-repairs.html) | Which coefficient recovers a trace? | A semilinear map, a bound on integer lifts and a vector test for transposition. |
| [631–640 · Étale site](lifting-one-root-at-a-time.html) | How can an empty column give a cover? | A local choice, the agreement condition and a geometric stalk with transport. |
| [641–650 · Trace functions](make-a-line-out-of-a-cover.html) | Which sheaf has a Gauss sum as its total? | A product of two characters, with a rule for the omitted point and for extension fields. |
| [651–660 · Coefficients](which-prime-counts-the-roots.html) | What does a compatible matrix certify? | The exact reduction square and product condition in gln, plus the separate geometric comparison to request. |
| [661–670 · Compact supports](one-point-changes-the-bottom-degree.html) | What is lost by deleting a point? | A boundary quotient with its eigenvalues and the product formula for an open curve times a line. |
| [671–680 · Sign cohomology](why-the-sign-stalk-disappears.html) | Where do the two middle dimensions live? | A finite pushforward argument, a tame dimension check and a determinant with a specified domain. |
| [681–690 · Genus two](matching-the-first-count.html) | How many counts determine a quartic? | Two traces, the exterior coefficient, a pairing and predictions that orbit counts and weights can test. |
| [691–700 · Legendre family](move-one-branch-value.html) | Why does a symmetric-square sum stay at −3? | An exact moment, two shears, a compact polynomial and the extra factor after deleting one setting. |

Use [the cumulative exam](output/pdf/defend-the-family.pdf) with the Legendre setting 3 over eleven. Require separate explanations of the loss of one x-column and the loss of one t-setting. Return to the two eigenvalues of a single good fiber. How should a local operator on another space be scaled to supply the same polynomial?

## From a lattice to two distinct lifts

In [Volume VIII](spectra-book.html), give the group a lattice, two index changes and the same point count as in the final geometry workshop. Which count gives the Fourier coefficient? Which gives the trace after changing the field? Keep the square root of the norm in view when moving from one action to another.

| Unit | Question for the group | What the reader carries forward |
| --- | --- | --- |
| [701–710 · Lattices](two-scales-at-seven.html) | Why sum these matrices? | A quotient by the compact group, classified by elementary divisors and counted by reduction. |
| [711–720 · Compositions](a-finite-average-inside-k.html) | How often does one endpoint occur? | A convolution with a central return and a separate all-index recurrence. |
| [721–730 · Induced representation](a-character-on-a-triangle.html) | Which square root belongs on the diagonal? | A compact fixed section and the two parameters behind its eigenvalue. |
| [731–740 · Vertices and edges](from-a-section-to-a-wave.html) | Which step feels the scalar? | A radial coefficient, its decay and two measurements at an oriented edge. |
| [741–750 · Whittaker functions](one-shell-outside-the-integers.html) | Why does one side of the sequence disappear? | The conductor of an additive character and an integral giving the standard denominator. |
| [751–760 · Adelic lift](which-matrices-are-adelic.html) | Where does a change at a finite prime appear at infinity? | A representative of a marked lattice and the well-defined value of a lift. |
| [761–770 · Level eleven](send-a-finite-step-to-infinity.html) | Which normalization recovers the coefficients? | A named form, its arithmetic return and a special factor at a bad prime. |
| [771–780 · Old vectors](a-second-copy-at-higher-level.html) | How can a factor disappear? | A vector with a chosen eigenvalue and a correction to the series of squared coefficients. |
| [781–790 · Reading gln](how-to-insert-one-matrix.html) | What does the eigenfunction equation require? | A check of the insertion, orbit, exponent and subset sum, followed by the missing global hypotheses. |
| [791–800 · Lifting](the-actual-three-by-three-map.html) | Can two matching triples lead to different global outcomes? | The adjoint and symmetric squares, the ambiguity in the original pair and a test for self-twists. |

Use [the cumulative exam](output/pdf/defend-the-spectrum.pdf) to compare a lattice path, a trace and a tensor coefficient at 31. Ask the group to draw the space of all possible intermediate lattices when the endpoint is scalar. Which parts of that space should account for the two summands of a tensor square?

## From a space of choices to a placed tensor

In [Volume IX](convolution-book.html) start with the paths at a fixed lattice endpoint. Ask how their geometry can be read in a decomposition. Isolate the alternating representation in a third step. What changes when we treat its generator as a set of coefficients at distinct sites?

| Unit | Question for the group | What the reader carries forward |
| --- | --- | --- |
| [801–810 · Two modifications](a-line-of-intermediate-lattices.html) | How can one return hide a whole curve? | A graph chart, a tangent test and a resolution obtained by remembering one line. |
| [811–820 · The Satake comparison](cells-in-the-ordered-space.html) | How does a component supply a summand? | An intersection projector, a semismall map and the symmetry convention for tensor squares. |
| [821–830 · Three modifications](three-steps-make-a-flag.html) | How can a connected fiber have multiplicity two? | A pair of branches, a flag count and a line inside a tensor cube. |
| [831–840 · Secant geometry](seven-coordinates-for-a-product.html) | Where did one tangent dimension go? | A normal form for four general products and the signed relation on six remaining words. |
| [841–850 · The determinant tensor](read-the-three-skew-slices.html) | Can five terms ever become four? | A slice obstruction in every characteristic and a polynomial test for the closure over the complex numbers. |
| [851–860 · Positions](when-the-positions-merge.html) | What can be sent for the price of a wire? | Half the perimeter, a sum that breaks a proposed bound and a way to measure a record. |
| [861–870 · Two errors](rescue-one-identity-block.html) | Can a rank-one matrix imitate a large identity? | A determinant estimated twice, a losing approximation and the separate role of denominators. |
| [871–880 · Reading a matrix](divisors-of-rectangular-minors.html) | Can one exact reading recover the orders? | A normalized loss curve and a choice of scale that separates all digits when the rank is given. |
| [881–890 · Simultaneous comparison](average-the-embedding-logs.html) | What can change between two evaluations? | A law on places and functionals, concavity in scale and an actual record with deviations of both signs. |
| [891–900 · A three-leg defense](same-cuts-different-lengths.html) | Can a finite obstruction coexist with a sharp rate? | A large contraction obtained from the action on pivots, a lift of a unit minor and the exact collinear value. |

Give the [cumulative exam](output/pdf/defend-the-three-legs.pdf) at eleven. Have the group state when the coefficient field changes. In the [research readings](openai-math.html) compare the price specified for a matrix with the extra assumptions used to construct an arithmetic tensor curve. Which part of that construction is analogous to an ordinary finite-field point count?

## From two traces to a global transfer

In [Volume X](research-book.html) start with eight points at five. Ask where the additional points over a field of size 25 came from. The answer returns in a quartic polynomial. A cubic equation and a second modular form supply the new ingredient.

| Unit | Question for the group | What the reader carries forward |
| --- | --- | --- |
| [901–910 · First returns](twelve-pairs-over-five.html) | Why do 24 new points give twelve circles? | Orbit lengths, repetitions, graph intersections and a test of the analogy over the integers. |
| [911–920 · Local frequencies](poles-of-one-turn.html) | What does one place contribute to a sum over zeros? | Local pole strings, a finite Fourier comparison and a record of the factors left out. |
| [921–930 · A cubic field](three-residues-for-a-cubic.html) | What can a permutation of three letters tell us at a prime? | A two-dimensional representation, its sign and the inertia exception at 23. |
| [931–940 · Two ellipses](count-two-ellipses.html) | Can a theta series recover a cubic splitting type? | A class character, an eta product and a second all-prime comparison. |
| [941–950 · Artin products](the-sign-twist-comes-back.html) | Which fixed tensor disappears if we take invariants early? | A decomposition, a pole test and a comparison with a twisted plane. |
| [951–960 · Matching conventions](follow-the-inverse-through-both-files.html) | Can two different definitions describe the same match? | A test for arithmetic and geometric inverses, the weight shift and the order of the choices in two formal statements. |
| [961–970 · Local data](the-arrow-at-eleven.html) | Can a polynomial forget a nilpotent arrow? | A monodromy string, an action on its kernel and a reason to ask for more than eigenvalues. |
| [971–980 · The central order](when-the-two-halves-add.html) | Does a simple zero alone prove rank one? | A positive lower bound for a derivative and an independent descent on the twist by five. |
| [981–990 · Reading claims](rank-two-with-a-missing-row.html) | Which elliptic curves qualify for Paper I? | A short residue, a failed input, a valid six-root example and a comparison of proof obligations. |
| [991–1000 · A quartic](a-quartic-from-eight-and-thirty-two.html) | How do two modular forms know the count over a cubic field? | Two local computations, a correction at the prime square, two exceptional factors and a cuspidal transfer. |

Use the [exam](output/pdf/defend-the-quartic.pdf) to test the two calculations on fresh primes. Then [return to an earlier question](openai-math.html#return). A student who can find the missing term at a prime square should also be able to say why an identity of local polynomials by itself gives no theorem on the zeros of the global function.

## From a lost sign to an experiment you can defend

In [Volume XI](synthesis-book.html), hand the reader just one number, 320.
It counts the points of either of two curves over the field with 17² elements.
Ask for a measurement that could tell the curves apart and a measurement
that would still leave both possibilities open. Change the mathematical
language at each stop. The student has to explain what the change preserves.

| Unit | Question for the group | What the reader carries forward |
| --- | --- | --- |
| [1001–1010 · The missing sign](two-curves-one-archive.html) | Why can even the full tensor polynomial hide a twist? | Reconstruct two traces, choose a second action and defend the test in six languages. |
| [1011–1020 · A marked line](two-points-one-unmarked-line.html) | What survives when one marks a fiber? | Distinguish degree from a choice of frame, then count divisors using closed points. |
| [1021–1030 · Descent](a-sign-line-over-each-point.html) | How does a permutation of two sheets contribute a negative sign? | Count a product fiber two ways. Name the trace formula needed to pass from the finite sum to cohomology. |
| [1031–1040 · Prime filters](four-frequencies-one-table.html) | Can a weighted sum select just one class? | Reconstruct an indicator from characters. Account for the nonunits and the normalization. |
| [1041–1050 · Infinite progressions](a-dial-for-infinite-prime-sums.html) | What makes a finite filter say something about infinitely many primes? | Control the logarithm, higher powers and nonvanishing in small moduli. Keep the general theorem visible for later. |
| [1051–1060 · Placed tensors](four-sites-one-extra-sum.html) | Can moving the same four sites hide a rank difference? | Separate algebraic cuts from cuts visible to a geometric measurement. |
| [1061–1070 · Several places](one-law-before-the-test.html) | Who gets to choose first? | Fix a common law, allow for cancellation and distinguish surviving exponent cells from the words inside them. |
| [1071–1080 · Local statements](a-minus-sign-lost-in-the-type.html) | Can subtraction lose the answer before a proof begins? | Choose a type, retain multiplicities and test the scope of an equality using [runnable proofs](proofs/Seminar.lean). |
| [1081–1090 · Global statements](when-is-a-choice-global.html) | When can every place have an answer but no single witness work? | Break a proposed implication with two places. Inspect the order of choices and the dependencies of a proof. |
| [1091–1100 · Four twists](four-curves-in-the-archive.html) | Which two measurements are worth buying? | Check both calibrations, select independent questions, seal a forecast and bound the claim to its candidate family. |

The [Synthesis path](synthesis-path.html) takes twelve stops. Use the
[oral meetings](docs/proposals/grand-unified-seminar.html) for the opening
unit and the [written exam](output/pdf/defend-the-probes.pdf) after the
last one. Have a partner change one input without naming the new method.
Ask the student to choose a test again and explain whether the original
argument still works.

### What traces determine

Begin [Volume XII](recovery-book.html) with an identity matrix and a shear.
Give the class a choice of one input vector. Let a second team change the
basis before returning the matrix. Which measurement still makes sense?
Save both answers for the final workshop.

| Unit | Opening question | What the reader should defend |
| --- | --- | --- |
| [1101–1110 · Hidden motion](the-second-input.html) | Which vector moves? | Prove a power formula and separate equal traces by the dimension of a fixed space. |
| [1111–1120 · Extensions](negative-steps-on-the-plane.html) | Can an invariant line be split off? | Try to lift one quotient vector and derive the obstruction to a section. |
| [1121–1130 · Averaging](the-reflection-moves-the-kernel.html) | Can a projection be repaired? | Average its conjugates and locate the division by the group order. |
| [1131–1140 · Intertwiners](the-quarter-turn-equations.html) | How many maps commute with the action? | Compute the trace on maps, recover orthogonality and test the field assumption. |
| [1141–1150 · Triangle characters](six-moves-three-observations.html) | Which pieces make the observed row? | Recover multiplicities and predict a fixed dimension on restriction. |
| [1151–1160 · Cubic fields](choose-a-cubic-on-purpose.html) | Why do these roots carry the full triangle action? | Separate the jobs of irreducibility and the discriminant. |
| [1161–1170 · Frobenius](choose-the-prime-upstairs.html) | What can a factorization tell us? | Check inertia, orientation and the permutation polynomial at a prime. |
| [1171–1180 · Class coverage](the-group-that-both-reports-see.html) | Can a finite sample suffice? | Take a common quotient, name the density input and construct two actions when a class is missing. |
| [1181–1190 · Reduction](a-reflection-turns-into-a-shear.html) | Which evidence survives a change of field? | Reduce two lattices and separate equal simple factors from equal actions. |
| [1191–1200 · Reconstruction](unpack-and-repack-the-layers.html) | Which hypotheses restore uniqueness? | Prove the comparison for finite-image actions and repair it after changing the group or field. |

In each unit, pair six new mathematics lessons with three [Lean labs](proofs/Recovery.lean)
and a research workshop. Use the [short path](recovery-path.html) for
three stops per Red level. After [workshop 1200](workshop-what-traces-determine.html),
change the cubic and the field in the [written defense](output/pdf/defend-the-reconstruction.pdf).
Ask for one claim a finite calculation supports and one that requires a theorem.

## Local fields and reciprocity

[Volume XIII](reciprocity-book.html) asks what a local observation actually
measures. Start with an error divisible by five. Change the prime. By the
last unit, students must account for the real place as well. The question
from the first volume returns in sharper form. Why should a single rule
predict what happens at infinitely many primes?

| Lessons | Question to put to the class | What to listen for |
| --- | --- | --- |
| [1201–1210 · Precision](which-error-is-smaller.html) | When does a digit have exactly one successor? | Divide out the known error and test the derivative in the residue field. |
| [1211–1220 · Local extensions](a-ninth-residue.html) | How can two quadratic extensions have different measuring scales? | Normalize the uniformizer and compute the residue degree as a separate step. |
| [1221–1230 · Integral bases](the-missing-half-row.html) | When can a polynomial factorization give the wrong prime report? | Check the index of the order before reducing. |
| [1231–1240 · Inertia](who-keeps-the-chosen-prime.html) | Which movements disappear on the residue field? | Separate the stabilizer, inertia and the higher ramification groups. |
| [1241–1250 · Conductors](three-coordinates-one-survivor.html) | How can a missing factor carry an arithmetic cost? | Take the determinant on fixed vectors. Weight the lost dimensions along the filtration. |
| [1251–1260 · Norms](strip-off-the-power.html) | Which targets can a norm miss? | Test valuations and units separately. Give a witness when claiming membership. |
| [1261–1270 · Local reciprocity](what-the-norm-kernel-remembers.html) | Why can two opposite tables look identical? | An element of order two equals its inverse. Use order three to detect the convention. |
| [1271–1280 · Ray classes](an-ideal-with-a-denominator.html) | Can equivalent ideals separate after changing the modulus? | Exhibit the required generator or an obstruction to its existence. |
| [1281–1290 · Ideles](a-moving-exception.html) | Where does a missing sign belong? | List every nontrivial local factor and test a negative principal input. |
| [1291–1300 · Towers](restrict-a-cyclotomic-action.html) | Can three layers settle the growth law? | Separate a proof of norm compatibility from a forecast conditional on a valid range. |

The [short path](reciprocity-path.html) has twelve stops. After every three,
try one of the [Copper trials](docs/skillpaks.md#the-first-four-copper-stripes).
The [final workshop](workshop-defense-at-the-harbor.html) uses discriminant
−7. The [written defense](output/pdf/defend-the-splitting-rule.pdf) changes it
to −11. Listen for an argument at the prime two and an explanation of the
sign at infinity.

## A proposed graduate sequence

After [1100](workshop-defend-the-probes.html), what if even infinitely many
trace measurements cannot distinguish two actions? The [graduate plan](docs/proposals/graduate/README.md)
starts with that problem and ends with an independent defense. Explore
[the map of lessons 1101–2000](docs/proposals/graduate/index.html)
or use the [print guide and stripe record](output/pdf/graduate-roadmap.pdf).
This checkout covers the first eight levels through lesson 1300 and
Copper IV. [Copper V](docs/proposals/graduate/index.html#level-33) begins
the proposed work at 1301. The last two Copper stripes take us from
number fields to the geometry of special fibers.

## Where more study would help

Students who can handle the workshops can begin guided reading. Choose further work according to the argument a reader wants to follow. For rank geometry, develop proofs about projective varieties and their defining ideals. For the geometry of shtukas, study schemes, sheaves and cohomology beyond the worked curve and graph models. For the analytic side of Langlands, develop complex analysis, harmonic analysis and representations of local groups. For the tensor preprints, keep a record of norms, places, allowed local maps, asymptotic quantifiers and exact source statements. Test a claim on a new example before enlarging the glossary.
