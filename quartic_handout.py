"""Build the Volume X examination and separate teacher key on the quartic."""

from fractions import Fraction as Q

from check_research import (cubic_roots, eta_product, expect, extension_count, field_factor,
                            modular_factor, prime_count, reciprocal, residue, sign, theta_difference)
from exam_pages import Exam, options


def check_data():
    """Recount both fields and recover the answers by separate calculations."""
    curve = eta_product([4, 4, 8, 8], 1681)
    artin = eta_product([1, 23], 1681)
    expect(artin, theta_difference(1681), "theta")
    for p, f, roots, first, last, new, poly in [
        (37, 2, [13], 40, 1440, 700, [1, 0, 70, 0, 1369]),
        (41, 3, [], 32, 69152, 23040, [1, 10, 59, 410, 1681]),
    ]:
        expect(cubic_roots(p), roots, "A1")
        expect((prime_count(p), extension_count(p, f)), (first, last), "A2 fields")
        expect(last-first, new*f, "A2 orbits")
        expect(field_factor(p), poly, "A3")
        expect(modular_factor(p, curve[p], artin[p]), poly, "B1")
        expect(curve[p*p]*artin[p*p]+p*sign(p), reciprocal(poly, 2)[2], "B2")
    expect((field_factor(2), field_factor(23)), ([1], [1, 0, 23]), "B3")
    r, c = Q(81, 100), Q(22, 100)
    expect(2*r**9/(9*c*(1-r**4)) < Q(267, 1000), True, "C1")
    expect(len({(s*5**a, s*2**a*5**b) for s in (-1, 1) for a in (0, 1) for b in (0, 1)}),
           8, "C2")
    expect((sign(5), curve[5], curve[7]), (-1, -2, 0), "D1")
    expect(residue(8, 6), ([1, 8, 8, 0], 129, -64, True), "D2")


def handout(fonts, output):
    check_data()
    e = Exam(fonts, output, "X", 1000, "Defend the quartic", "One transfer, two independent calculations")
    e.page("Defend the quartic",
           "A    /    From fields to factors     ·     24 points     ·     Allow 120 minutes for all four sheets.")
    e.note("THE CASE    /    Use extra paper for proofs. Report the local answers in T = p to the power −s.",
           "Take C with y² = x³ − x, and the field M cut out by h = X³ − X − 1. Its discriminant is −23. "
           "Take the following measurements as given. Counts include infinity. Above p a place of "
           "residue degree d contributes 1 − t Tᵈ + pᵈT²ᵈ with t = pᵈ + 1 minus its count.")
    e.table([73, 125, 100, 90, 138], [
        ("Prime", "Roots of h", "Base count", "Degree f", "Count over pᶠ"),
        ("37", "13 only", "40", "2", "1,440"),
        ("41", "None", "32", "3", "69,152"),
    ])
    e.item("A1", "Recover the places", 6,
           "Give all residue degrees above each prime. On the complex plane V of triples with sum "
           "zero, Frobenius permutes the coordinates. Deduce its trace b and determinant ε at each "
           "prime without multiplying matrices.", 2)
    e.item("A2", "Count first appearances", 8,
           "For each row count the orbits of exact length f. Compute the trace a over the base and "
           "the trace over the larger field from counts. Check the second trace by raising the two "
           "curve roots of sum a and product p to the power f.", 3)
    e.item("A3", "Divide out the constants", 10,
           "Multiply the factors for the places above p. Explain why exactly one base factor comes out, "
           "including when h has no root. Exhibit both quartics. Show the full multiplication check "
           "at 41 in the common variable T.", 3)

    e.page("A second calculation", "B    /    From two modular forms to one denominator     ·     26 points")
    e.note("INDEPENDENT INPUT    /    Solve B even if A is incomplete.",
           "The coefficients of F = η(4z)²η(8z)² at 37 and 41 are −2 and 10. For G = η(z)η(23z), "
           "take half the difference of the representation counts by x² + xy + 6y² and "
           "2x² + xy + 3y². At 37 both counts vanish. At 41 the first vanishes and the second "
           "has exactly the solutions ±(2,3). The signs ε are −1 and 1 respectively.")
    e.item("B1", "Reconstruct all four coefficients", 10,
           "Take α + β = a from F with αβ = p. Take u + v = b from G with uv = ε. Use αu, αv, βu, βv "
           "to derive all the coefficients of the product of 1 − zT over the four entries z. "
           "Compute the two polynomials and compare with A.", 3)
    e.item("B2", "Test a shortcut at the square", 8,
           "A reader multiplies the coefficients of F and G at each index. At each prime compare "
           "that answer at the square with the T² coefficient of the reciprocal quartic. Use the "
           "two quadratic recurrences. Find a formula for the difference including its sign.", 4)
    e.item("B3", "Restore two exceptional factors", 8,
           "At two C has no inertia invariants and V is unramified. At 23 C is good with trace zero "
           "and decomposition and inertia on the cubic are the same swap group. Give each "
           "denominator. At 23 compare the dimensions of the fixed space in V tensor V and "
           "the tensor of the fixed spaces. Exhibit a missing vector.", 4)

    e.page("Two meanings of one", "C    /    A separate curve and its central derivative     ·     24 points")
    e.note("USE THESE ESTIMATES    /    E has equation y² = x³ − 25x and a negative reflection sign.",
           "Reflection forces L(1) = 0. Half of L′(1) is a sum of aₙ E₁(cn)/n. Its first term exceeds "
           "0.626. Only indices equal to one modulo four can contribute and a₅ = 0. Use "
           "|aₙ| ≤ 2n and E₁(cn) < 0.81ⁿ/(0.22n). A calculator is allowed.")
    e.item("C1", "Spend less information", 8,
           "Without finding any further coefficients, bound all remaining terms in absolute value "
           "by a geometric series starting at nine. Show L′(1) > 0.71. What does the sign alone "
           "leave undecided? What if you apply the same bound starting at five?", 3)
    e.table([128, 127, 133, 138], [
        ("Point", "U = (0,0)", "V₀ = (5,0)", "P = (−4,6)"),
        ("Kummer pair", "(−1,−5)", "(5,2)", "(−1,−1)"),
    ])
    e.item("C2", "Remove the torsion factor", 10,
           "Local tests leave (σ5ⁱ, σ2ⁱ5ʲ) with σ a sign and i,j bits. Show that the three pairs "
           "above generate all allowed pairs under multiplication modulo squares. Use the "
           "descent exact sequence and |E(Q)[2]| = 4. Determine rank and the two-primary part "
           "of the Tate–Shafarevich group.", 3)
    e.item("C3", "Translate the two numbers", 6,
           "Use the rational Kummer comparison under this vanishing and the identification of the "
           "twisted L-function with L(E,s + 1). At which point do you compare orders? What finite "
           "dimension do you obtain? Name a further identification a formal statement may require.", 3)

    e.page("How far does the proof go?", "D    /    Global inputs and the scope of the sources     ·     26 points")
    e.note("THEOREMS YOU MAY USE    /    Return to C and the two modular forms of B.",
           "Let π be the unitary representation of F. The other input is induced from a class character "
           "μ of order three over K = Q(√−23), with conjugate μ⁻¹. Use quadratic base change, "
           "Ramakrishnan’s Theorem M and the standard L-function theorem for cuspidal GL₄.")
    e.item("D1", "Prove cuspidality", 10,
           "Base change of π is cuspidal unless the quadratic character of K fixes π by twisting. "
           "The transfer is then cuspidal if the quotient of conjugate μ by μ does not fix the base "
           "change. Test the first twist at five, where ε = −1 and a = −2. Why is seven with a = 0 "
           "less useful? Test the second on scalar matrices. Relate s to the unitary variable.", 4)
    e.item("D2", "Audit a short residue", 8,
           "Take D with rows (1,8),(8,64). Reduce entrywise to centered residues modulo 2ᵏ. "
           "Paper I requires a positive Euclidean norm strictly below 2 to the power k − 1. "
           "Check k = 6 and k = 7. Compare the ranks at six. Does taking tensor powers of D and "
           "its residue at six increase the guaranteed exponent of two in their difference?", 4)
    e.item("D3", "Write the conclusion you can defend", 8,
           "Separate the classical continuation result, a multiset operation in gln, and a claim "
           "about zeros of an incomplete L-function in openai/math. What prevents using the "
           "non-CM hypothesis of Paper I on C? What does matching a challenge header to a "
           "solution header establish?", 3)

    e.page("From fields to factors", "A    /    Teacher key     ·     24 points     ·     Accept equivalent exact arguments.")
    e.note("GRADING PRINCIPLE",
           "Give credit for reasoning carried through with an earlier arithmetic slip. Require "
           "an independent calculation in B. A polynomial copied from A supplies no such evidence.")
    e.table([70, 105, 83, 125, 143], [
        ("Prime", "Degrees", "b, ε", "New orbits", "Two traces"),
        ("37", "1 and 2", "0, −1", "700", "−2 and −70"),
        ("41", "3", "−1, 1", "23,040", "10 and −230"),
    ])
    e.item("A1", "Read the permutation", 6,
           "Neither prime divides 23. Over 37 the remaining quadratic has no root, so Frobenius is "
           "a transposition. Over 41 a rootless cubic is irreducible, giving a three-cycle. "
           "Remove the constant line from the permutation space. Its trace and determinant are one. "
           "The plane trace is the number of roots less one, its determinant the permutation sign.\n"
           "Give two each for the degrees, traces and signs.")
    e.item("A2", "Pass to first returns", 8,
           "The extension degrees are prime, so every point outside the base has orbit size f. "
           "Thus (1440 − 40)/2 = 700 and (69152 − 32)/3 = 23040. At 37 the traces are 38 − 40 = −2 "
           "and 1370 − 1440 = −70. Check 4 − 74 = −70. At 41 they are 42 − 32 = 10 and "
           "68922 − 69152 = −230. Check 1000 − 3·41·10 = −230.\n"
           "Give two for the orbit reason, two for the counts, two for traces and two for checks.")
    e.item("A3", "The constant line is global", 10,
           "Each cycle of length d replaces a curve root α by the factor 1 − αᵈTᵈ, by multiplying "
           "over d-th roots of unity. Tensoring the three-letter permutation representation with "
           "the curve therefore gives the upstairs polynomial. Its constant direction contributes "
           "one copy of the curve in every case. At 37 this cancels the degree-one factor, leaving "
           "1 + 70T² + 1369T⁴. At 41 there is still a constant vector (1,1,1). Check\n"
           "(1 − 10T + 41T²)(1 + 10T + 59T² + 410T³ + 1681T⁴) = 1 + 230T³ + 68921T⁶.\n"
           "Give two each for the cycle argument, constants, each quartic and the check at 41.")

    e.page("From forms to factors", "B    /    Teacher key     ·     26 points")
    e.note("THE COMMON DENOMINATOR    /    Good primes",
           "In ascending order the five coefficients are 1, −ab, ε(a² − 2p) + pb², −pεab, p². "
           "The sign ε is a determinant. Even when b vanishes, a quadratic term can remain.")
    e.item("B1", "Pair by the curve root", 10,
           "For α the two terms multiply to 1 − αbT + α²εT². Replace α by β and multiply. "
           "The cross product at degree two is αβb². The other two contributions sum to "
           "ε(α² + β²). At degree three use α²β + αβ² = pa. At degree four ε² = 1.\n"
           "At 37 the counts give b = 0, so the second coefficient is −(4 − 74) = 70. At 41 "
           "b = (0 − 2)/2 = −1, giving 100 − 82 + 41 = 59. The full lists are (1,0,70,0,1369) "
           "and (1,10,59,410,1681). These match A.\n"
           "Give two for b, two for pairing, two for the remaining coefficients and two per list.")
    e.table([72, 110, 116, 116, 112], [
        ("Prime", "F at p²", "G at p²", "Product", "Quartic inverse"),
        ("37", "−33", "1", "−33", "−70"),
        ("41", "59", "0", "0", "41"),
    ])
    e.item("B2", "Recover the lost cross term", 8,
           "The diagonal product is (a² − p)(b² − ε). The reciprocal coefficient is a²b² minus "
           "the quadratic coefficient above. Subtracting the diagonal gives pε. A trace match "
           "at primes alone cannot validate this shortcut at squares.\n"
           "Give two each for the two formulas, subtraction and numerical checks.")
    e.item("B3", "Take invariants after tensoring", 8,
           "At two no vector survives since V has trivial inertia action. The factor is 1. At 23 "
           "the surviving line of V has trivial quotient action. The answer is 1 + 23T². If x and y "
           "are swap eigenvectors of signs + and −, both x tensor x and y tensor y are fixed. "
           "Taking fixed vectors early gives only the first, losing the second.\n"
           "Give two per denominator, two for dimensions and two for the lost vector.")

    e.page("Two meanings of one", "C    /    Teacher key     ·     24 points")
    e.item("C1", "Use only the vanishing at five", 8,
           "Set r = 0.81. The absolute contribution starting at k is at most "
           "2rᵏ/(0.22k(1 − r⁴)) for k = 5 or 9. Indeed the coefficient bound cancels n once "
           "and we replace the remaining 1/n by 1/k. Each next possible term costs a further "
           "factor r⁴. For k = 9 this is below 0.267. Half of the derivative exceeds "
           "0.626 − 0.267 = 0.359. Doubling gives more than 0.718. Hence the order is one. "
           "The odd sign alone allows order three or higher odd orders. For k = 5 the bound "
           "exceeds one and does not establish positivity.\n"
           "Give two each for the geometric sum, estimate, conclusion on order and failed bound.")
    e.note("CHECK THE DIVISION BY TWO",
           "The estimate applies to half the slope. The finite descent below divides by a torsion "
           "factor of four. These two adjustments have independent origins.")
    e.item("C2", "Count actual classes", 10,
           "In a product of the three given pairs, a factor of five in the first slot detects V₀. "
           "A factor of five in the second detects U. With both absent a negative first slot detects "
           "P. Thus all eight products are distinct. Each is allowed and eight is the local upper "
           "bound. By injectivity of the Kummer map these exhaust the Selmer group. Its quotient "
           "by rational classes is the subgroup of the Tate–Shafarevich group killed by two.\n"
           "This subgroup vanishes, so no nonzero element of two-power order can exist. Repeated "
           "doubling of such an element would give one of order two. By finite generation "
           "the rational quotient by doubles has size 4 times two to the rank. Thus the rank is one.\n"
           "Give two each for independence, exhaustion, exact sequence, two-primary step and rank.")
    e.item("C3", "Compare at zero", 6,
           "The argument s + 1 equals one at s = 0. The order there is one. The finite Selmer "
           "space for the rational two-adic Tate module has dimension one by the Kummer comparison "
           "and the vanishing above. To use a target formulated with geometric extensions one still "
           "has to identify the specified extension classes, including local conditions, with that space.\n"
           "Give two for the shift, two for dimension and two for the remaining comparison.")
    e.note("SCOPE", "This is a calculation for E. It gives no automatic order for the degree-four product of B.", True)

    e.page("The scope of the proof", "D    /    Teacher key     ·     26 points")
    e.item("D1", "Two obstructions to clear", 10,
           "At five twisting changes the unitary trace from −2/√5 to 2/√5. Hence the quadratic "
           "self-twist fails and the base change is cuspidal. At seven both traces are zero. "
           "On zI a character twist on GL₂ multiplies the central character by the square of the "
           "twisting character, since the determinant is z². Any self-twist therefore has square "
           "one. But the quotient μ⁻¹/μ equals μ, of order three.\n"
           "Theorem M now supplies a cuspidal GL₄ transfer. Write u = s − 1/2 so that dividing "
           "each curve root by √p gives exactly the factor in B evaluated in the original variable.\n"
           "Give two each for five, seven, the scalar test, use of the criterion and the shift.")
    e.item("D2", "A fixed precision in every power", 8,
           "At six the centered matrix R has last entry zero. Its squared norm is 129 below "
           "32² and determinant −64. D has rank one and R has rank two. At seven the last entry "
           "is at a tie, so even that entry has magnitude 64 and the strict test fails. All products "
           "remain congruent modulo 64. Choose one lower-right entry and every other entry upper "
           "left. The two products differ by exactly 64 at every positive power.\n"
           "Give two each for the strict test at six, the ranks, the tie and the witness in each power.")
    e.item("D3", "A defensible conclusion", 8,
           "Cuspidality gives an entire standard L-function, with the corresponding shift for the "
           "classical product. The tensor operation in gln gives the list of pairwise products. "
           "Identifying forms and proving their equations in that framework takes more work. "
           "Entireness does not locate the zeros required by the incomplete-function target.\n"
           "Over the complex numbers (x,y) maps to (−x,iy) on C. This order-four automorphism "
           "fixes infinity, witnessing complex multiplication. The non-CM premise fails. Equal "
           "headers establish agreement of the compared statements as text. Checking proof terms, "
           "dependencies and the intended mathematical interpretation are additional tasks.\n"
           "Give two each for continuation, the multiset and zero distinction, CM and source status.")
    e.note("REVISIT", "Use 901–910 and 991–993 for A, 921–950 and 994–995 for B, 971–980 for C, "
           "and 951–960, 981–990 and 997–1000 for D.", True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-quartic.pdf")
    handout(args.fonts, args.output)
    print(args.output)
