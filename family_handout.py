"""Build the Volume VII examination and key on a cubic, a quintic and a family."""

from math import comb

from check_geometry import ClassroomField, expect
from exam_pages import Exam, options


def check_data():
    """Recount the examination inputs before printing."""
    k = ClassroomField(11, 1)
    f = [0, 3, -4, 1]
    expect([k.squares[k.value(f, x)] for x in k.elements], [1, 1, 2, 1, 2, 0, 0, 2, 2, 2, 2], "A")
    expect(-sum(comb(5, j)**2*3**j for j in range(6)) % 11, 7, "A2")
    expect(ClassroomField(11, 2).count(f), 128, "B")
    f = [1, 1, 0, 1, 0, 1]
    h = ClassroomField(5, 2)
    rows = [[h.squares[h.value(f, (x, y))] for x in range(5)] for y in range(5)]
    expect([sum(row) for row in rows], [10, 3, 8, 8, 3], "C1")
    expect([ClassroomField(5, r).count(f) for r in range(1, 5)], [7, 33, 130, 689], "C2")
    expect([12-k.count([0, t, -1-t, 1]) for t in range(2, 11)],
           [0, -4, -4, 4, 0, -4, 4, 4, 0], "D1")
    expect([3+v*v-q for v, q in [(-4, 11), (-6, 121)]], [8, -82], "D3")


def handout(fonts, output):
    check_data()
    e = Exam(fonts, output, "VII", 700, "Defend the family", "Two base lines, three return polynomials")
    e.page("Defend the family", "A    /    Recover a curve     ·     24 points     ·     Allow 105 minutes for the four student sheets.")
    e.note("THE CASE    /    Use extra paper for calculations. Reserve your conclusions for these sheets.",
           "Over eleven let E be the smooth completion of y² = f(x) = x(x − 1)(x − 3). Throughout, "
           "Nᵣ counts points over the rth extension of the specified field. Use geometric Frobenius on "
           "cohomology. For a smooth complete curve use Nᵣ = 1 + qʳ − Tr(Fʳ on H¹).")
    e.item("A1", "Repair the missing chart", 8,
           "Put u = 1/x and v = y/x². Write the equation near infinity, prove smoothness and find the pole "
           "orders of x and y. Determine the geometric branch values, the genus and the number of rational "
           "points over u = 0. Explain why one height there is consistent with a cover of degree two.", 4)
    e.item("A2", "Recover a residue before counting", 10,
           "On the overlap work modulo functions regular on either chart. Find a basis of the quotient. "
           "Raise its representative to the eleventh power. Explain why the surviving scalar is the coefficient "
           "of x¹⁰ in f⁵ and compute it. Use the character sum to identify this scalar with the trace modulo "
           "eleven, then use the Hasse interval to predict the integer.", 5)
    e.item("A3", "Check the prediction", 6,
           "List the height counts in x order from 0 to 10. The nonzero squares are 1, 3, 4, 5, 9. "
           "Find N₁ and P(T) = det(1 − TF on H¹). Where did the determinant coefficient come from? "
           "Give the T² coefficient of the reciprocal as well.", 3)

    e.page("A sign on the input line", "B    /    Remove one column     ·     24 points     ·     Keep the base of each sheaf explicit.")
    e.note("PERMITTED INPUTS",
           "Take characteristic-zero ℓ-adic coefficients with ℓ = 3. Use proper base change, the smooth "
           "curve trace formula, its compact-support version and the localization sequence. For a tame "
           "system of rank d on a projective line missing s geometric points use χ with compact supports "
           "equal to d(2 − s). Wild inertia is trivial in the cases below.")
    e.item("B1", "The sign line", 8,
           "Push constants down the completed double cover from A. Describe the splitting on the whole "
           "x-line including infinity. Let U omit the branch values and K be the sign line on U. Relate H¹ with compact supports of K to the original curve. Find all three dimensions and check their alternating sum.", 3)
    e.item("B2", "An empty column", 10,
           "Compute the first two sums of the stalk traces of K over all points of U in the corresponding fields. "
           "Then delete x = 5. Determine the new middle polynomial, its dimension and the two changed "
           "sums. Explain the second change by counting the actual heights above 5 in the two fields. "
           "Give N₂ for the original curve.", 4)
    e.item("B3", "Check the reduction map", 6,
           "At levels 9 and 3 let maps of the residue groups be multiplication by 5 and 1 respectively. "
           "Test compatibility at 4 and repair the lower map. Would compatible reductions and a correct "
           "determinant suffice to identify a proposed two-dimensional matrix with the return on E? "
           "Explain the scope of a text comparison with the gln definitions.", 3)

    e.page("A different genus", "C    /    Rebuild four roots     ·     24 points     ·     For this sheet only the ground field has size 5.")
    e.note("A NEW EQUATION",
           "Use the smooth completion of y² = h(x) = x⁵ + x³ + x + 1. In the field of 25 elements take "
           "w² = 2 and write x = a + bw. Its fifth power is a − bw. A nonzero A + Bw is a square exactly "
           "when A² − 2B² is a square in the base field. Count a zero value separately.")
    e.item("C1", "Fill the missing row", 10,
           "Prove the roots of h are simple and compute the genus. List the five height counts over the base "
           "field. Each entry below is the total over all a at a fixed b in the larger field. Show the five "
           "norms or heights at b = 2, explain the symmetry and find N₁ and N₂.", 3)
    e.table([126, 80, 80, 80, 80, 80], [
        ("b", "0", "1", "2", "3", "4"), ("Total heights", "10", "3", "?", "?", "3"),
    ])
    e.item("C2", "Use the pairing", 8,
           "Recover the two power traces, then the second elementary coefficient. Use the nondegenerate "
           "alternating pairing with multiplier five to derive the last two coefficients of det(1 − TF). "
           "Test the root sizes by grouping the roots of the characteristic polynomial into reciprocal pairs.", 4)
    e.item("C3", "Reserve a prediction", 6,
           "Predict N₃ and the number of closed points of degree three. If the right side of the equation "
           "were multiplied by 2, which of N₁, N₂ and N₃ would change? Give all three new totals.", 3)

    e.page("Move the third root", "D    /    Delete a curve     ·     28 points     ·     Return to the ground field of eleven elements.")
    e.note("THE FAMILY",
           "Replace 3 in f by t. On the projective t-line V missing 0, 1 and infinity let L have the "
           "H¹ of each completed fiber as its stalk. Use Katz’s theorem that L is tame and its geometric "
           "monodromy has Zariski closure SL₂. Write S for its symmetric square. Use duality, the trace "
           "formula and the tame Euler rule from B.")
    e.item("D1", "Three different squares", 10,
           "Check t = 3 from A and complete the blanks by reflection. Sum the traces, the traces on the "
           "tensor square, those on S and the traces of the second return on L over these nine settings. "
           "Which of these sums, if any, gives the sum of the traces on L over all settings in the field of 121?", 3)
    e.table([85] + [49]*9, [
        ("t", "2", "3", "4", "5", "6", "7", "8", "9", "10"),
        ("Trace", "0", "?", "−4", "4", "0", "−4", "4", "?", "?"),
    ])
    e.item("D2", "The missing degree", 10,
           "Prove the compact outer groups of S vanish using two shears. Compute the middle dimension. "
           "Use the supplied identity Σ a(t)² = Q(Q − 2) − 3 over every extension of size Q on the smooth "
           "open to recover the middle polynomial. Do these data determine the fixed-space dimension?", 4)
    e.item("D3", "Remove t = 3", 8,
           "Give the new middle polynomial, dimension and first two middle traces. Compare this deletion "
           "with B2. Can either polynomial by itself certify a match with a named modular form?", 3)

    e.page("From charts to a trace", "A    /    Score the argument as well as the prediction     ·     24 points")
    e.note("MARKING THE EXAM    /    Student sheets 1–4     ·     Teacher sheets 5–8",
           "The twelve items total 100 points. Use a consistent geometric return convention. Award equivalent "
           "arguments with a stated convention and carry arithmetic errors forward when marking later steps. "
           "Require a reason for every change of dimension.", True)
    e.item("A1", "A simple branch at infinity", 8,
           "Substitution gives v² = u(1 − u)(1 − 3u). At (0, 0) the derivative of the right side in u is "
           "one, so v is a parameter and u has order two. The affine roots are distinct, and off them the "
           "height derivative is nonzero. Since x = 1/u and y = v/u², the pole orders are 2 and 3.\n"
           "The four simple branch values are 0, 1, 3 and infinity. Tame Riemann–Hurwitz gives "
           "2g − 2 = −4 + 4 = 0, hence g = 1. The fiber at u = 0 has one rational point but algebra "
           "basis 1, v with v² = 0. Give two each for the chart, smoothness and orders, branch and genus, "
           "and the length of the fiber.")
    e.item("A2", "One gap after taking powers", 10,
           "All Laurent terms without y come from one chart or the other. The y terms from the first chart "
           "have x-exponent at least zero, those from v times powers of u at most −2. This leaves e = y/x. "
           "The power e¹¹ = y f⁵/x¹¹ keeps just the x¹⁰ coefficient of f⁵.\n"
           "After removing x⁵, expand the other two fifth powers. The desired coefficient is the negative "
           "sum of the squared binomial coefficients of order five times 3ʲ for j from 0 to 5. It is "
           "−(1 + 75 + 900 + 2700 + 2025 + 243) = −5944, congruent to 7.\n"
           "The trace is minus the character sum, hence minus the sum of f⁵ modulo eleven. Only exponent "
           "ten contributes, with power sum −1, as the degree is fifteen and the constant sum is zero "
           "modulo eleven. Only −4 in the Hasse interval from −2√11 to 2√11 has residue 7. "
           "Give two each for the gap, exponent, coefficient, character step and lift.")
    e.item("A3", "Distinguish a polynomial from its reciprocal", 6,
           "Heights are 1, 1, 2, 1, 2, 0, 0, 2, 2, 2, 2. The total with infinity is 16. The alternating "
           "pairing gives determinant eleven. Thus P = 1 + 4T + 11T² and the reciprocal has T² coefficient "
           "16 − 11 = 5. Give two each for enumeration, determinant with sign, and reciprocal.")

    e.page("A deleted column", "B    /    Require the two bases to be identified by name     ·     24 points")
    e.note("KEEP THE SIGN",
           "On the input line the sign is the trace on a stalk. On the curve its sum is the negative of the "
           "middle trace. The invariant summand of the cover is still present at a branch point.", True)
    e.item("B1", "A rank-one system with two middle classes", 8,
           "A finite fiber has only H⁰, so by proper base change there are no higher direct images. On "
           "two labels the invariant functions form the constants and the difference gives K. At a branch "
           "there is one geometric label and the difference vanishes. Thus the pushforward splits as the "
           "constant sheaf plus K extended by zero. Division by two is allowed.\n"
           "The cohomology of the pushforward gives that of E. The constant summand accounts for all of "
           "H⁰ and H² and has no H¹ on the projective line. The remaining compact groups have dimensions "
           "0, 2, 0 with middle group H¹(E), compatibly with the return. The tame check is 1(2 − 4) = −2. "
           "Give two each for higher images, the splitting at all points, cohomology and the check.")
    e.item("B2", "One new rational stalk", 10,
           "The second power trace on E is 16 − 22 = −6. Hence N₂ = 122 + 6 = 128. The two sums on U "
           "are 4 and 6 by the compact degree-one sign. At 5 the value 5 · 4 · 2 is 7 modulo eleven, "
           "a nonsquare. The removed signs are −1 and +1, since it becomes square over the quadratic "
           "extension. The new sums are 5 and 5.\n"
           "There are zero and two heights. Subtracting the one baseline at each return gives those two "
           "removed signs. By localization the stalk injects into the new compact H¹ with old H¹ as "
           "quotient. The new determinant is (1 + T)(1 + 4T + 11T²) of degree three. Give two each "
           "for the original sums, N₂, the signs with heights, the new sums and the polynomial argument.")
    e.item("B3", "Compatibility has a precise scope", 6,
           "At level nine the output 20 reduces to 2 modulo three. The other route gives 1. Multiplication "
           "by 2 at the lower level repairs the square for every input. A compatible matrix with determinant "
           "eleven could still have the wrong trace. A text check of gln records definitions and signatures. "
           "It proves no comparison with E and certifies no Lean derivation. Give two each for the failure, "
           "the repair and the limit of the evidence.")

    e.page("Four roots, two counts", "C    /    Verify the field arithmetic separately from the pairing     ·     24 points")
    e.note("FIELD MODEL",
           "The fifth power is conjugation. At b = 0 an element may already belong to the base field "
           "while its available square roots still depend on the field of heights.", True)
    e.item("C1", "A grid from five inputs", 10,
           "At a derivative root 3x² + 1 = 0 gives x² = 3. Then h = 3x + 1, whose zero would lie in "
           "the base field where 3 is nonsquare. The five simple roots and infinity give six simple "
           "branch points, hence genus two. The base heights 2, 2, 0, 2, 0 give N₁ = 7.\n"
           "For b = 2 the pairs (A, B) in a order are (1, 1), (3, 2), (1, 0), (1, 0), (4, 2). The norms "
           "are 4, 1, 1, 1, 3 and heights 2, 2, 2, 2, 0. Conjugation exchanges b = 2 and 3, so both "
           "totals are eight. Hence N₂ = 1 + 10 + 3 + 8 + 8 + 3 = 33. Give two each for simplicity, "
           "genus, first count, computed row and second count with symmetry.")
    e.item("C2", "Pair and regroup", 8,
           "The traces are s₁ = −1 and s₂ = −7. The pair coefficient is (1 + 7)/2 = 4. The pairing "
           "identifies the inverse spectrum with the original divided by five. Its top exterior volume "
           "scales by 25, so e₄ = 25 and e₃ = 25s₁/5 = −5. Thus P = 1 + T + 4T² + 5T³ + 25T⁴.\n"
           "Factor as (1 − rT + 5T²)(1 − sT + 5T²). Then r + s = −1 and rs = −6, giving 2 and −3. "
           "Both lie strictly between −2√5 and 2√5. The two quadratic characteristic polynomials have "
           "conjugate roots of product five, hence modulus √5. Give two each for traces, e₂, pairing "
           "and polynomial, and the two-pair check.")
    e.item("C3", "A count saved for later", 6,
           "Newton gives s₃ = (−1)(−7) − 4(−1) + 3(−5) = −4. Thus N₃ = 126 + 4 = 130 and "
           "(130 − 7)/3 = 41 closed points have degree three. The nonsquare twist reverses odd traces "
           "and preserves even ones, giving counts 5, 33, 122. Give two each for the prediction, orbits "
           "and the twist reasoning.")

    e.page("A deleted curve", "D    /    A third polynomial on a different space     ·     28 points")
    e.item("D1", "Only nine of the new settings are old", 10,
           "By A the missing trace at 3 is −4. Substituting 1 − x at 1 − t negates the right side, "
           "and −1 is nonsquare. Thus 9 and 10 give 4 and 0. The trace sum is zero. Six squares "
           "of four give 96. Removing 9 · 11 yields −3 on S. Removing twice 99 gives −102 for "
           "the second returns on the old stalks.\n"
           "The full rank-two sum over 121 elements is −2. Completing the character sum over t gives "
           "zero by translation. The singular traces at 0 and 1 are χ(−1) and 1, now both one. Thus "
           "none of the four sums gives this answer. Give two each for reflection and entries, first "
           "and square sums, projection, second powers and the full extension sum.")
    e.item("D2", "From the shears to the middle return", 10,
           "A nonzero section of a lisse system on the connected geometric open cannot have proper "
           "support, so H⁰ with compact supports vanishes. By duality test invariants in the dual of S. "
           "An invariant quadratic Ax² + Bxy + Cy² is invariant on the Zariski closure. Substituting "
           "(x + y, y) forces 2A = A + B = 0. Substituting (x, y + x) forces C = 0. Thus the top "
           "group vanishes. The tame Euler number is 3(2 − 3) = −3, giving dimension three.\n"
           "Subtract Q(Q − 2) from the supplied sum. The answer −3 gives every middle trace equal "
           "to 3 by the degree sign. Newton or the trace logarithm gives (1 − T)³. The identity and a "
           "size-three unipotent Jordan block have these traces with fixed dimensions three and one. "
           "Give two each for H⁰ and duality, shears, dimension, trace to polynomial and the ambiguity.")
    e.item("D3", "The deleted stalk now has rank three", 8,
           "At t = 3 the eigenvalues of S are α², 11, β². The two squares sum to −6 and multiply "
           "to 121. Excision adds this stalk to the middle group. The new polynomial is "
           "(1 − T)³(1 − 11T)(1 + 6T + 121T²) of degree six. The middle traces are "
           "3 + 16 − 11 = 8 and 3 + 36 − 121 = −82. In B the deletion was a sign line on the "
           "x-base. Here it is a symmetric square on the t-base. A named modular match requires "
           "independent comparison data. Give two each for the stalk, product and degree, both traces, "
           "and the scope of the comparison.")
    e.note("RETURN TO THE EVIDENCE",
           "Revisit 601–630 for the residue, 631–660 for local systems and coefficients, 661–680 "
           "for deletion, 681–690 for the quartic and 691–700 for the family. Ask which extra factor "
           "would change if the deleted parameter were replaced by a closed pair.", True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-family.pdf")
    handout(args.fonts, args.output)
    print(args.output)
