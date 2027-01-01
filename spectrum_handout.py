"""Build the Volume VIII examination and key on two forms at thirty-one."""

from check_spectra import eta_product, expect, heights, lattices, shells
from exam_pages import Exam, options


def check_data():
    """Check the numerical inputs in two independent models."""
    p = 31
    h = heights(p, 11)
    expect([sum(h[i:i+8]) for i in range(0, p, 8)], [8, 4, 8, 4], "A1 blocks")
    expect(sorted({x*x % p for x in range(p)}),
           [0, 1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25, 28], "A1 squares")
    expect([(1+4*(x**3-x*x-10*x-20)) % p for x in range(8, 16)],
           [29, 14, 21, 12, 11, 11, 5, 17], "A1 discriminants")
    a = p-sum(h)
    expect(a, 7, "A1")
    expect(shells(p, 1, 1), 1024, "A2")
    expect([len(lattices(p, 2, b)) for b in (True, False)], [992, 993], "A2")
    b = a*a-p
    c = eta_product(p*p, (1, 11))
    expect([c[11], c[p], c[p*p]], [1, a, b], "A3")
    expect([b, (a*a-2*p)**2-p*p, b*b-2*p*b], [18, -792, -792], "D1")
    expect([p-sum(heights(p, 32)), eta_product(p, (4, 8))[p]], [0, 0], "D2")


def handout(fonts, output):
    check_data()
    e = Exam(fonts, output, "VIII", 800, "Defend the spectrum", "Two newforms at thirty-one")
    e.page("Defend the spectrum", "A    /    Rebuild the local data     ·     24 points     ·     Allow 110 minutes for all four student sheets.")
    e.note("THE CASE    /    Use extra paper for calculations. Record your conclusions on these sheets.",
           "Take p = 31. Use the given correspondence between the level eleven curve y² + y = "
           "x³ − x² − 10x − 20 and the normalized weight two newform f = η(z)²η(11z)² of trivial character. "
           "Write a for its coefficient at p. The table counts affine points by x. The squares modulo 31 "
           "are 0, 1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25 and 28.")
    e.table([126, 100, 100, 100, 100], [
        ("x range", "0–7", "8–15", "16–23", "24–30"),
        ("Points", "8", "?", "8", "4"),
    ])
    e.item("A1", "Restore the missing block", 8,
           "Give the eight discriminants. Complete the count on the smooth projective curve, find a and "
           "give the arithmetic roots α, β. Convert them to the unitary pair and check their sizes.", 3)
    e.item("A2", "Count the intermediate choices", 8,
           "From a rank two lattice L take two successive steps of index p. Count the paths, the cyclic "
           "endpoints and all endpoints. Explain the multiplicity of each kind of endpoint by inspecting "
           "the quotient of L.", 3)
    e.item("A3", "Separate three measurements", 8,
           "On the fixed line take the first neighbor sum to act by a and the scalar pI by one. Evaluate "
           "the cyclic sum of radius two, the sum over all index p² lattices and the trace of the square "
           "of geometric Frobenius on H¹. Identify the coefficient of f at p².", 3)

    e.page("Two ways to test a vector", "B    /    Compare averages and Fourier values     ·     26 points")
    e.note("NORMALIZATIONS",
           "Use a unit spherical vector v and its matrix coefficient φ. Write wₘ for the Whittaker value at "
           "diag(pᵐ, 1) of the same vector, with w₀ = 1. The additive character is trivial on the integers "
           "of the local field and nontrivial on p⁻¹ times those integers. Use mass one on the units for "
           "multiplicative integration.")
    e.item("B1", "Average the translates", 6,
           "Evaluate φ at radii one and two. Show where the populations and the cyclic sum enter. Explain "
           "why there is a single value on each shell when central scaling acts trivially.", 3)
    e.item("B2", "Detect the missing half of the sequence", 10,
           "Prove wₘ = 0 for m < 0 using an upper unipotent matrix. For m ≥ 0 use the p triangular "
           "representatives with top row (p, b) and the last representative diag(1, p) to derive the "
           "recursion from the eigenvalue. Find w₁ and w₂ and explain why B1 gives different values.", 4)
    e.item("B3", "Combine one good and one bad place", 10,
           "Compute the coefficient at 11p², the corresponding finite Whittaker ratio and the shift t in "
           "the classical series Σ aₙ n⁻ᵗ from the unitary integral with weight |y| raised to s − 1/2. "
           "Use multiplicativity and split multiplicative reduction at eleven. Identify the local standard "
           "denominator there in X = 11⁻ˢ. Does its degree imply a spherical vector?", 4)

    e.page("Which factor changed?", "C    /    Modify a vector and compare two products     ·     24 points")
    e.note("TWO NORMALIZATIONS OF A PRODUCT",
           "Use Vf(z) = f(pz) and U extracting coefficients at multiples of p. For the product question "
           "use u = α/√p and v = β/√p. Let hᵣ be the sum of uʲvʳ⁻ʲ over 0 ≤ j ≤ r. Compare the series "
           "with coefficients hᵣ² to the tensor series with four Euler roots u², uv, vu, v².")
    e.item("C1", "A change at level 341", 8,
           "Given Uf = af − pVf and UVf = f, construct a vector with first coefficient one and U eigenvalue "
           "α. Derive its classical Euler factor at p. Explain how to distinguish this linear denominator "
           "from the one in B3 by examining the ambient representation.", 3)
    e.item("C2", "Test the first agreement", 8,
           "Calculate the linear and quadratic coefficients of both product series. Explain the first "
           "discrepancy by an identity or by listing the degree two terms. Give the factor that converts "
           "the diagonal series to the tensor series and justify it in all degrees.", 4)
    e.item("C3", "Try the same rule at eleven", 8,
           "Take N(e₂) = e₁ and N(e₁) = 0. Give e₁ weight 1/√11 and e₂ weight √11. Apply the "
           "sum of N acting on the first and on the second tensor factors. Find the tensor factor from the weights on the kernel. "
           "Calculate the correction to the squared coefficient series at eleven. When does it first appear?", 4)

    e.page("From one place to a lift", "D    /    Separate local computation, global input and statement     ·     26 points")
    e.note("THEOREMS YOU MAY USE",
           "For these GL₂ forms, strong multiplicity one identifies representations agreeing at almost all "
           "primes. Use Gelbart and Jacquet for the lift with trivial central character. It is cuspidal in "
           "the absence of nontrivial self-twists, and automorphic but noncuspidal in the quadratic induction "
           "case detected by a nontrivial self-twist.")
    e.item("D1", "Transport the pair", 10,
           "Form the unitary symmetric square. Give all three orbit sizes and eigenvalues in the rank "
           "three Satake convention. Restore the geometric determinant polynomial and calculate the trace "
           "over the quadratic extension in two ways. Which ambiguity survives on reversing the lift?", 4)
    e.item("D2", "Produce two global verdicts", 10,
           "Compare f with the normalized level 32 form g = η(4z)²η(8z)² of the same weight and character. "
           "Compute the first proper rank three eigenvalue of g at 31. Use the support of g, the character "
           "modulo four and the two theorems above to classify both lifts. For f you may assume any "
           "ramified local twist lowers the degree of its standard denominator to zero.", 4)
    e.item("D3", "Test a proposed proof against the source", 6,
           "In the pinned gln Ramanujan Statement, could the zero function pass HasSatake for an arbitrary "
           "triple? State the separate IsCuspForm requirements and test norms 31 and 961 against the extra "
           "condition of RamanujanBeyondDegreeOne. What does D1 actually establish?", 3)

    e.page("One count, three traces", "A    /    Follow the extra return to the scalar lattice     ·     24 points")
    e.note("MARKING THE EXAM    /    Student sheets 1–4     ·     Teacher sheets 5–8",
           "These twelve items total 100 points. Credit equivalent descriptions of the local models with "
           "consistent scales. Carry an arithmetic slip through later parts without charging for it twice. "
           "In D2 insist on an argument at almost every place for the self-twist.", True)
    e.item("A1", "One point over infinity", 8,
           "Complete the square. The equation for (2y + 1)² is one plus four times the cubic. The eight "
           "residues are 29, 14, 21, 12, 11, 11, 5 and 17. Only 14 and 5 contribute, with two roots each. "
           "There are 24 affine points and one at infinity. Thus a = 32 − 25 = 7. Solve Z² − 7Z + 31 "
           "= 0 for (7 ± 5i√3)/2. Their common squared size is (49 + 75)/4 = 31, so division by √31 gives "
           "a unitary pair of product one.\n"
           "Give two each for the discriminants, complete count and trace, roots, and scale with size.")
    e.item("A2", "The only branching endpoint", 8,
           "An index p choice is a line in the reduction. Each step has p + 1 = 32 choices, giving 1,024 "
           "paths. A cyclic quotient of order p² has exactly one subgroup of order p, hence one intermediate "
           "lattice. The alternative quotient is the plane killed by p. Only pL gives this quotient and it "
           "allows all 32 lines as intermediates. That leaves 992 cyclic endpoints and 993 endpoints in all.\n"
           "Give two each for path count, cyclic uniqueness, the plane with its multiplicity, and endpoints.")
    e.item("A3", "Subtract once for each return", 8,
           "Squaring the first sum gives 49 on the line. Remove 32 copies of the scalar to obtain 17. Put "
           "one back to get 18, which is also α² + αβ + β² and hence the coefficient at 961. The power "
           "trace α² + β² is 49 − 62 = −13. This last computation uses the square of each root separately.\n"
           "Give two each for cyclic, all-index and power values with reasons, and the coefficient match.")
    e.note("FOLLOW UP",
           "Ask for the point count over the quadratic extension. The answer is 1 + 961 + 13 = 975. "
           "The wrong substitution of the Fourier coefficient gives 944.", True)

    e.page("The vector and its test", "B    /    Check the character before using the recurrence     ·     26 points")
    e.item("B1", "One value per shell", 6,
           "Pair a translate with the fixed unit vector. Compact invariance of the two entries makes φ "
           "constant on double cosets. Elementary divisors up to scalar give one double coset per radius. "
           "Each sum of translates pairs to the eigenvalue times the squared norm one, so divide by the "
           "number of terms. The answers are 7/32 and 17/992. The second divisor counts cyclic endpoints.\n"
           "Give two for the invariance argument and two per value with the averaging step.")
    e.item("B2", "The last term steps inward", 10,
           "For an integral upper entry t one can insert n(t) on the right by invariance. Moving it left "
           "across diag(pᵐ, 1) changes the entry to pᵐt. For m < 0 this can have nontrivial phase and wₘ "
           "must equal that phase times itself. Hence wₘ vanishes. For m ≥ 0 the p upper entries pᵐb all "
           "have phase one. The last term is a central p times the previous diagonal. Thus "
           "7wₘ = 31wₘ₊₁ + wₘ₋₁. With w₀ = 1 this gives 7/31 and (49 − 31)/961 = 18/961. Left "
           "unipotent equivariance replaced the compact average, changing both the boundary and the weights.\n"
           "Give two each for vanishing, the p equal terms, the inward term, both values, and comparison.")
    e.item("B3", "The exponent supplied by the norm and vector", 10,
           "The split node gives local classical denominator 1 − T and coefficient one at eleven. "
           "Multiplicativity gives 1 × 18 = 18 at n = 10,571. In weight two the finite ratio is aₙ/n, "
           "here 18/10,571. On these shells the norm is 1/n. With unit mass the contribution is "
           "aₙ/n multiplied by n to the power 1/2 − s, giving aₙ divided by n to the "
           "power s + 1/2. Thus t = s + 1/2 and T = X/√11 locally. This is the Steinberg factor "
           "with denominator 1 − X/√11. There is a line fixed at level eleven and no full compact fixed vector.\n"
           "Give two each for coefficient, ratio, exponent, denominator and fixed spaces.")
    e.note("A QUICK CHECK",
           "Seven divided by thirty-one is a Whittaker value. Seven divided by the square root of "
           "thirty-one is the unitary trace. Ask which power in the integral relates them.", True)

    e.page("Two different cancellations", "C    /    Recover the factor from its defining space     ·     24 points")
    e.item("C1", "A choice inside the old space", 8,
           "Take F = f − βVf. Its first coefficient is one, since Vf starts at p. Applying U gives "
           "(a − β)f − pVf = α(f − βVf). Repeated extraction gives αʳ at pʳ. Equivalently V multiplies "
           "the Dirichlet series by p to the power −t. This cancels the β factor, leaving 1/(1 − αT) "
           "for T = p to the power −t. The underlying representation still has a spherical line and its "
           "own quadratic standard factor. The split special representation at eleven lacks such a line.\n"
           "Give two each for normalized vector, action, Euler factor and comparison of representations.")
    e.item("C2", "An extra copy of one", 8,
           "Both linear coefficients are (u + v)² = 49/31. The diagonal second coefficient is "
           "(18/31)² = 324/961. Put A = u² and B = v². Summing hᵣ² = (Aʳ⁺¹ − 2 + Bʳ⁺¹)/(u − v)² "
           "by three geometric series gives (1 + X)/((1 − AX)(1 − X)(1 − BX)), since uv = 1 and "
           "u and v are distinct here. The tensor denominator has two factors 1 − X. Divide the diagonal "
           "series by 1 − X² to obtain the tensor series. Its second coefficient is 324/961 + 1 = 1,285/961.\n"
           "Give two each for the common first term, both second terms, the all-degree sum and correction.")
    e.item("C3", "The correction moves forward by one degree", 8,
           "Write ij for the tensor of vectors i and j. Both 12 and 21 go to 11. The image of 22 is 12 + 21, "
           "so the rank is two. The kernel has basis 11 and "
           "12 − 21, of weights 1/11 and one. The tensor factor is 1/((1 − X/11)(1 − X)). The diagonal "
           "series from B3 is 1/(1 − X/11). The correction 1/(1 − X) changes even the linear term, "
           "from 1/11 to 12/11.\n"
           "Give two each for kernel with dimension, weights and tensor, diagonal, and first discrepancy.")
    e.note("QUESTION FOR A RETURN VISIT",
           "If the eigenvalue chosen in C1 were β, which part of the representation would change? "
           "Only the selected line in the two-dimensional space would change.", True)

    e.page("The scope of the conclusion", "D    /    One triple cannot stand in for a global form     ·     26 points")
    e.item("D1", "A rank three determinant", 10,
           "The triple is (u², 1, v²). Lines and planes in dimension three both number 31² + 31 + 1 "
           "= 993, and the full scalar has one term. The two proper elementary sums both equal 18/31. "
           "Scale each by 31 and the product by one to get 18, 18, 1. Multiply each parameter by 31 for "
           "1 − 18T + 558T² − 29,791T³. The trace at the second power is 18² − 2 × 558 = −792. "
           "From A3 it is also (−13)² − 961 = −792. Negating both standard roots leaves all products "
           "fixed, so the standard trace could be either 7 or −7 at fixed determinant.\n"
           "Give two each for triple and sizes, scaled sums, polynomial, both computations, and ambiguity.")
    e.item("D2", "Why two lifts behave differently", 10,
           "The eta product for g is q times a series in q⁴. Its coefficient at 31 vanishes, so the "
           "first eigenvalue is 0² − 31 = −31. At odd primes the character modulo four preserves traces "
           "by this support and preserves determinants by squaring. Strong multiplicity one gives a "
           "nontrivial self-twist and the exceptional noncuspidal lift. For f a self-twist must be quadratic "
           "by the scalar action. Ramification would change a positive local degree to zero. The self-twist is "
           "therefore trivial on finite units. Its real component is trivial on positive reals by connectedness. A rational can match all "
           "finite valuations and the real sign of an idele. Dividing by it proves triviality. The lift "
           "of f is cuspidal by the stated theorem.\n"
           "Give two each for support and value, matching at odd primes, both theorems, the local degree test and the idele argument.")
    e.item("D3", "A missing hypothesis matters", 6,
           "Zero is compact invariant and satisfies every orbit equation with both sides zero. IsCuspForm "
           "requires a nonzero continuous bounded function, left invariant by rational points over the "
           "base field, with all proper block constant terms zero. Only 961 passes the nonprime norm test. "
           "D1 verifies the predicted local numbers and unit moduli. It supplies neither a function satisfying "
           "the quantified requirements nor the universal implication.\n"
           "Give two each for the zero test, cusp fields, and norm test with the limit of the evidence.")
    e.note("BACK TO THE BOOK",
           "Use 701–740 for A, 741–770 for B, 771–780 for C and 781–800 for D. Compare the two "
           "Ramanujan predicates at lines 67–73 of GaussianModel/Ramanujan/Statement.lean.", True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-spectrum.pdf")
    handout(args.fonts, args.output)
    print(args.output)
