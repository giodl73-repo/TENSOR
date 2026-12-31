"""Build the Volume VI examination on a new twist, with a separate worked key."""

from fractions import Fraction
from math import isqrt

from exam_pages import Exam, options


def check_data():
    """Check the exam data directly from the defining equations."""
    def counts(p):
        return [sum((y*y - x**3 + 19**2*x) % p == 0 for y in range(p)) for x in range(p)]

    def slices(m):
        return [sum(2 if y2 else 1 for x in range(-isqrt(m//2), isqrt(m//2)+1)
                    if (y2 := m-8*z*z-2*x*x) >= 0 and isqrt(y2)**2 == y2)
                for z in range(isqrt(m//8)+1)]

    if counts(7) != [1, 2, 1, 2, 0, 1, 0] or [p-sum(counts(p)) for p in (7, 13, 19)] != [0, -6, 0]:
        raise ValueError("Recheck the curve")
    if slices(19) != [4, 4] or slices(137) != [4, 8, 0, 0, 6]:
        raise ValueError("Recheck the ternary counts")
    if not (Fraction(601, 1000) < 4*Fraction(655488, 10**6)/Fraction(436, 100)
            < 4*Fraction(655534, 10**6)/Fraction(435, 100) < Fraction(603, 1000)):
        raise ValueError("Recheck the interval")
    if not 80*Fraction(19, 20)**201 < Fraction(28, 10**4):
        raise ValueError("Recheck the truncation tolerance")


def handout(fonts, output):
    check_data()
    e = Exam(fonts, output, "VI", 600, "Defend the center", "Local factors and the central value of a quadratic twist")
    e.page("Defend the center", "A    /    Recover the factors     ·     24 points     ·     Allow 90 minutes for all four sheets.")
    e.note("THE CASE    /    Keep your calculations on the student sheets or attach extra paper.",
           "For odd positive squarefree m let Eₘ be y² = x³ − m²x. Take m = 19 until another value is specified. "
           "Write Pₚ(T) for the local denominator and cₙ for the coefficients of the product of the reciprocals. "
           "Record a prediction for L(E₁₉, 1) now. Revisit it on sheet D.")
    e.item("A1", "Two counts, two explanations", 8,
           "At 7 list the number of heights y above each x. At 19 use the parametrization (t², t³) of the "
           "reduced cubic and justify the count. Include infinity in both. Compute p + 1 − #E₁₉(Fₚ) for "
           "both projective equations. Check smoothness before interpreting the answers.", 4)
    e.item("A2", "What survives inertia?", 8,
           "Use the base data below. The twist has square class d = −19. At 2 an odd unit congruent to 5 "
           "modulo 8 gives an unramified quadratic extension. At an odd prime a unit gives an unramified "
           "or trivial character, and odd valuation gives a tame quadratic character. Recover the fixed "
           "dimensions, local denominators and conductor costs at 2, 7 and 19. Give the full conductor.", 2)
    e.table([119, 125, 138, 144], [
        ("Base E₁", "Fixed dimension", "Swan contribution", "Trace if needed"),
        ("2", "0", "3", "—"),
        ("Odd primes", "2", "0", "At 13 use +6"),
    ])
    e.item("A3", "An independent good prime", 8,
           "Apply the square test to d at 13. Give P₁₃(T), c₁₆₉ and c₈₂₈₁, where 8281 = 7² · 13². "
           "What would the coefficient at 19² be if someone inserted the good formula with trace zero?", 2)

    e.page("Rebuild the series", "B    /    Move from shells to a newform     ·     26 points     ·     Explain the measures and signs.")
    e.note("INPUTS FROM THE COURSE",
           "Take the normalized weight-two newform f for E₁, of level 32 and trivial character. Its coefficients "
           "are bₙ. Use the twist theorem at coprime conductor, the good Hecke recurrence, and f|W₃₂ = −f. "
           "Write χ for the quadratic character modulo 19. U(x) translates by x. W(Q) has rows (0, −1), (Q, 0).")
    e.item("B1", "A measure that respects dilation", 8,
           "On the nonzero 7-adic numbers give the unit group multiplicative mass one. Integrate |x|ˢ "
           "over the nonzero integral elements by shells for Re(s) > 0. Formally replace the shell variable "
           "7⁻ˢ by αT and βT for the two parameters at 7. Recover the reciprocal of your denominator. "
           "Explain the change with additive measure giving the integers mass one.", 4)
    e.item("B2", "Restore every coefficient", 10,
           "In the sum of χ(a) f(z + a/19) over units a, divide by G = Σ χ(a) exp(2πia/19), given nonzero. "
           "Derive the coefficient for a unit frequency and for a multiple of 19. Use the result at 13 and explain "
           "which facts identify the full curve series. Account for multiples of 2 as well as powers of 19.", 4)
    e.item("B3", "Check one matrix, then prove the pattern", 8,
           "Pair a with b satisfying 32ab ≡ −1 modulo 19. Set A = (1 + 32ab)/19. At a = 2 find b between "
           "1 and 18 and check the determinant of γ with rows (A, a), (32b, 19). Prove the identity "
           "U(a/19) W(32 · 19²) = 19 γ W(32) U(b/19) for every unit a.", 4)

    e.page("Reflect the integral", "C    /    Derive the sign and bound a tail     ·     24 points     ·     Use arithmetic normalization.")
    e.note("MELLIN INPUT",
           "Call the normalized twisted form g and its level N. Put H(t) = g(it/√N). Its completed function is "
           "the integral of H(t) tˢ dt/t from zero to infinity, initially in a right half-plane. A Fricke "
           "eigenvalue ε gives H(1/t) = −ε t² H(t). At infinity H decays exponentially.")
    e.item("C1", "Follow the sign out of the sum", 8,
           "Show the partner map in B3 is a permutation and find χ(b)/χ(a). Explain the roles of the "
           "scalar 19 and γ in weight two. Deduce the Fricke eigenvalue of g and the sign w in reflection. "
           "For comparison find w for m = 55 using the analogous product of the characters at 5 and 11.", 4)
    e.item("C2", "Center the two halves", 10,
           "Write the completion using N, Γ(s) and the curve L-function. Split the integral at one "
           "and change variables in its lower part. Justify the resulting continuation and reflection. "
           "Which of 19 and 55 must have a central zero from this argument alone? What can be said "
           "about the parity of the order at one in both cases?", 5)
    e.item("C3", "Audit a tiny decimal", 6,
           "At m = 19 derive the series at one in powers of r = exp(−2π/√N) from your two integrals. "
           "Use |cₙ| ≤ 2n, r < 0.95 and 0.95²⁰¹ < 0.000035. If a partial sum through 200 were 0.001, "
           "would that estimate certify nonvanishing? Treat the partial sum as hypothetical.", 3)

    e.page("A verdict with evidence", "D    /    Separate an exact value from a sign     ·     26 points     ·     Revisit your prediction.")
    e.note("SUPPLIED THEOREM    /    Tunnell, Theorem 3, in the ratio used in lesson 596",
           "Let Rₕ(m) count signed integer triples with 2x² + y² + hz² = m, including zeros. Set "
           "D(m) = R₃₂(m) − R₈(m)/2. For the odd squarefree cases here, "
           "L(Eₘ, 1) / L(E₁, 1) = D(m)² / √m. You may use 0.655488 < L(E₁, 1) < 0.655534.")
    e.item("D1", "Settle the original case", 10,
           "Calculate both counts at 19. Exhibit the absolute pairs (|x|, |y|) that contribute and explain "
           "each multiplicity. Give the central ratio and bound the value between consecutive multiples "
           "of 0.001 or within an interval of width 0.002. Use 4.35 < √19 < 4.36.", 3)
    e.item("D2", "Try the same sign at 137", 8,
           "The entries below are counts of signed pairs at one fixed nonnegative z for h = 8. Verify "
           "the last entry. Recover both ternary counts from this one row. Determine the root number, the "
           "central value and the strongest conclusion about the order justified by these data.", 3)
    e.table([126, 80, 80, 80, 80, 80], [
        ("z", "0", "1", "2", "3", "4"), ("Signed pairs", "4", "8", "0", "0", "6"),
    ])
    e.item("D3", "What would a cofinite test notice?", 8,
           "At 13 give the parameter multiset and distinguish it from the zeros in T. Suppose a table "
           "replaces the factor at 19 by the reciprocal of 1 + 19T². Relate the error to your answer A3. "
           "Can agreement outside a finite set detect it? State what the Matching comparison in gln "
           "requires about lifts and why the table is insufficient to prove reciprocity.", 3)

    e.page("Which factor disappeared?", "A    /    Mark the argument as well as the arithmetic     ·     24 points")
    e.note("MARKING THE EXAM    /    Student sheets 1–4     ·     Teacher sheets 5–8",
           "The twelve questions total 100. A prediction earns no points by itself. Accept a different valid "
           "calculation with its conventions stated. Carry an isolated numerical error forward, awarding "
           "credit for subsequent reasoning when the method still applies.", True)
    e.item("A1", "Same subtraction, different geometry", 8,
           "At 7 the height counts in x order from 0 are 1, 2, 1, 2, 0, 1, 0. With infinity that gives eight. "
           "At 19 the equation is y² = x³. The origin comes from t = 0. Else x ≠ 0 and t = y/x recovers the "
           "parameter, so there are 19 affine points and one at infinity. Both differences vanish.\n"
           "At 7 the roots 0, ±19 are distinct. At 19 both affine derivatives vanish at the origin. "
           "At infinity the derivative in Z of Y²Z − X³ + 361XZ² equals one at [0,1,0]. "
           "Give two each for the two counts, the two differences together and the smoothness test.")
    e.table([87, 96, 137, 109, 97], [
        ("Prime", "Fixed", "Denominator", "Tame cost", "Swan"),
        ("2", "0", "1", "2", "3"),
        ("7", "2", "1 + 7T²", "0", "0"),
        ("19", "0", "1", "2", "0"),
    ])
    e.item("A2", "Pay for lost directions", 8,
           "Since −19 ≡ 5 modulo 8 the inertia at 2 is unchanged. At 7 the twist stays unramified. "
           "At 19 a tame inertia element acts as −I on the old unramified plane and fixes no direction. "
           "Good reduction holds elsewhere. The exponent is codimension plus Swan, giving N = 2⁵ · 19² = "
           "11552. Give two per justified row and two for the conductor.")
    e.item("A3", "Invert before reading coefficients", 8,
           "The nonzero squares modulo 13 are 1, 3, 4, 9, 10, 12. The residue 7 reverses the trace to −6. "
           "Thus P₁₃ = 1 + 6T + 13T². Inversion gives 36 − 13 = 23. At 7² one gets −7, hence "
           "c₈₂₈₁ = −161 by coprimality. The false factor gives −19 at 361 instead of zero. "
           "Give two each for the sign, denominator, inverse calculation and false coefficient.")

    e.page("Which series did we build?", "B    /    Read an integral locally and a translate globally     ·     26 points")
    e.item("B1", "A unit shell at every depth", 8,
           "Write x = 7ᵏu with k ≥ 0 and u a unit. The shells all have multiplicative mass one by invariance. "
           "The integral is Σ 7⁻ᵏˢ = 1/(1 − 7⁻ˢ), absolutely convergent in the stated region. "
           "Taking two such series formally gives 1/((1 − αT)(1 − βT)) = 1/(1 + 7T²) since "
           "α + β = 0 and αβ = 7.\n"
           "The additive mass of the same shell is (1 − 1/7)7⁻ᵏ. That integral is "
           "(1 − 1/7)/(1 − 7⁻¹⁻ˢ). Give two each for shell masses, the sum, the product and the additive comparison.")
    e.note("WHEN TO ASK FOR A RETRY",
           "A student using the additive measure may get the correct first coefficient zero. Ask for the "
           "mass of the units and the mass one step deeper. Compare those numbers before expanding a series.")
    e.item("B2", "Reindex at a unit, cancel at zero", 10,
           "For a unit n put u = an modulo 19. The sum equals χ(n)G because χ(n) is its own inverse. "
           "If 19 divides n, all phases are one and multiplication by a nonsquare negates the sum. "
           "Thus cₙ = χ(n)bₙ. At 13 the sign is negative since 13 is a nonsquare at 19. "
           "The coefficient is −6, agreeing with A3.\n"
           "Reciprocity gives χ(p) = (−19/p) at every good odd p. The two Euler recurrences agree there. "
           "All positive powers of 19 disappear by the filter. All even coefficients already vanish on the base. "
           "Multiplicativity gives the series. The coprime twist theorem supplies the newform at level 32 · 19². "
           "Award two each for reindexing, cancellation, the test at 13, good factors and the remaining identification.")
    e.item("B3", "Where the scalar comes from", 8,
           "At a = 2 one gets b = 8, A = 27 and 27 · 19 − 2 · 256 = 1. In general 19A − 32ab = 1. "
           "Both products have rows (32 · 19a, −1), (32 · 19², 0). The upper right of the second product "
           "is −19A + 32ab. Its lower right vanishes by cancellation. Give two each for b, the determinant, "
           "the first product and the second product.")

    e.page("Where did the sign enter?", "C    /    Check the normalization at the middle     ·     24 points")
    e.item("C1", "Two signs have different jobs", 8,
           "The pairing is unique and symmetric, hence an involution. Its character ratio is χ(−32), since "
           "inverting signs does nothing. The scalar acts trivially and γ has determinant one with lower left "
           "divisible by 32. It fixes f by the level and trivial character. Reindexing the translations therefore "
           "gives ε = −χ(−32), so w = −ε = χ(−2).\n"
           "At 19 the residue −2 is 6², giving w = +1. At 5 the sign is negative and at 11 it is positive, "
           "giving w = −1 at m = 55. Give two each for the permutation, the character ratio, the slash action "
           "and both reflection signs.")
    e.note("THE SPLIT AT ONE",
           "Λ(s) = (√N/(2π))ˢ Γ(s) L(E₁₉, s)\n"
           "Λ(s) = ∫ from 1 to infinity of H(t) [tˢ + w t²⁻ˢ] dt/t")
    e.item("C2", "Trace the lower half", 10,
           "In the lower integral put t = 1/u. The endpoints reverse, dt/t = −du/u, and H(1/u) = w u² H(u). "
           "This gives the displayed split. Exponential decay dominates both powers uniformly for s in compact "
           "sets, so it continues to an entire function. Swapping s and 2 − s multiplies the result by w.\n"
           "At one the prefactor is finite and nonzero. A Taylor expansion there has only even powers for 19 "
           "and only odd powers for 55. The functions are not identically zero since the leading coefficient "
           "is one. Only 55 has a forced zero. Give two each for the completion, substitution, continuation, "
           "reflection and parity including possible order zero.")
    e.item("C3", "Error larger than the proposed signal", 6,
           "At one the halves agree. Integrating each exp(−2πnt/√N) from one to infinity and dividing out "
           "√N/(2π) gives 2 Σ cₙrⁿ/n. Absolute convergence follows from the given bound and r < 1. "
           "The omitted part has magnitude at most 4r²⁰¹/(1 − r), below 80 · 0.000035 = 0.0028. "
           "The interval around 0.001 includes zero. Give two each for the normalized sum, bound and verdict.")
    e.note("CHECK A MISSED SIGN",
           "A negative Fricke eigenvalue produces a positive reflection sign here. Ask for the factor from "
           "squaring the imaginary argument before evaluating either central value.", True)

    e.page("What did we actually prove?", "D    /    Sum the four scores only after the student has explained the boundary case     ·     26 points")
    e.item("D1", "The coefficient may be negative", 10,
           "At z = 0 solve 2x² + y² = 19. Only (|x|, |y|) = (3, 1) works, giving four pairs. For h = 8 "
           "and each z = ±1 the remainder is 11, with (1, 3) and four sign choices. No larger |z| works. "
           "For h = 32 only z = 0 contributes. Thus R₈ = 12, R₃₂ = 4, D = −2 and the ratio is 4/√19.\n"
           "The bounds 4 · 0.655488/4.36 and 4 · 0.655534/4.35 place the value strictly between 0.601 "
           "and 0.603. Give two each for the zero slice, nonzero slices, totals, ratio and interval.")
    e.item("D2", "A zero concealed by even parity", 8,
           "At z = 4 the remainder is 9. The pairs (0, ±3) and (±2, ±1) give six. Double the nonzero "
           "slices to obtain R₈ = 4 + 2(8 + 0 + 0 + 6) = 32. Use the even z slices for h = 32 to obtain "
           "R₃₂ = 4 + 2(0 + 6) = 16. Then D = 0 and the central value is zero. Since 137 ≡ 1 modulo 8, "
           "w is positive. The order is positive and even. Neither exact order two nor the rational rank follows "
           "from this argument. Give two each for the six, the counts, the value and the parity conclusion.")
    e.item("D3", "A missing prime is still missing", 8,
           "The parameters are −3 ± 2i. The zeros in T are their reciprocals. The fabricated denominator "
           "inserts c₃₆₁ = −19, yet changes no comparison outside 19. A test on a cofinite set cannot rule it out.\n"
           "At the included places compare the full multiset after coefficient transport for every prescribed lift. "
           "The adic comparison uses the inverse of an arithmetic lift. The related unramified predicate uses "
           "degree −1. One table provides neither the formal objects and hypotheses nor a proof of that comparison. "
           "Give two each for parameters versus zeros, the changed coefficient, the finite exception and the lift condition.")
    e.note("RETURN TO THE EVIDENCE",
           "Review 501–540 for local dimensions, 541–570 for the Euler product and integrals, 571–590 "
           "for the sign, and 591–600 for exact values and the scope of Matching. Ask which conclusion "
           "changed between 19 and 137 and which theorem supplied the extra information.", True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-center.pdf")
    handout(args.fonts, args.output)
    print(args.output)
