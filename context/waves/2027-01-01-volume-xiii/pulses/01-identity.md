# 01 · Which error survives?

## Starting point

The active checkout is `giodl73-repo/TENSOR` on `codex/volume-xiii`,
based on `31c5e78575c9510acf8341d7320ca3680d6076da`. The RADIX
course ends at 400. Follow the [TENSOR plan](../../../../docs/proposals/graduate/README.md)
for lesson numbers, activity order, belt capacities and the shorter path.

    git remote get-url origin
    git rev-parse HEAD
    git archive --format=zip --output=.local/volume-xiii/base.zip 31c5e78575c9510acf8341d7320ca3680d6076da

## The first decision

Carry the question from [1200](../../../../workshop-what-traces-determine.html)
into [1201](../../../../which-error-is-smaller.html). We know what many
primes can tell us about a representation. What can one prime tell us about
an approximation? For x² + 1, the errors at 2 and 7 are 5 and 50.
Count consecutive factors of five before reading the explanation. The
second guess wins by one digit. Change only the second guess to 4.
The new error is 17. The first guess now wins. At three the two original
errors tie. A first lesson needs all three outcomes.

At [1210](../../../../workshop-a-root-with-no-child.html), compare x² = 18
and x² = 36 over the 3-adic integers. Each equation has the single root
zero modulo three and three lifts modulo nine. In both, write x = 3u.
At the next precision the first equation asks for the nonsquare 2 in the
field of three elements. The second asks for 1, giving six residues
modulo 27 and two actual roots, 6 and −6. Ask why a zero derivative by
itself could not have settled either question.

## Evidence

    py -3.12 -X utf8 .local/volume-xiii/unitcheck.py 121
    py -3.12 -X utf8 verify_examples.py --reciprocity-unit 121

The first command belongs to the isolated authoring copy. The second
uses the maintained check on the integrated course. The ten worked
checks, three Lean excerpts, workshop and reviews passed. The first
unit averaged 29.80/32. Its browser run covered 148 states at two widths
and ten A4 prints totaling 23 pages.

At the branch transition, ask a learner to defend each use of the
derivative. No classroom response was collected. Continue with
[the unit-by-unit record](02-reciprocity.md).
