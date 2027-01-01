"""Build the Volume IX examination and teacher key on the alternating tensor."""

from fractions import Fraction
from math import prod

from check_convolution import (alternating_array, contractions, expect, flags, progression,
                               tangents, two_steps, wedge)
from exam_pages import Exam, options


def check_data():
    """Check the examples without relying on the answers printed in the key."""
    p = 11
    _, counts = two_steps(p)
    expect((sum(counts.values()), sum(n*s for n, s in counts.items())), (133, 144), "A1")
    expect(flags(p), (1, 23, 1596), "A3")
    expect(tangents(), [7, 14, 21, 26, 27], "B1")
    alternating_array()
    expect(wedge(18, -18), (9, -2*18**9), "B2")
    expect(progression(3, 2), Fraction(33, 256), "C1")
    expect((Fraction(81, 2)*4/8, Fraction(41)*4/8), (Fraction(81, 4), Fraction(41, 2)), "C2")
    expect(prod([2, 3, 3])**2*6, 1944, "C3")
    expect([r[-1] for r in contractions()], [80, 78], "D2")


def handout(fonts, output):
    check_data()
    e = Exam(fonts, output, "IX", 900, "Defend the three legs", "From a flag to the price of an array")
    e.page("Defend the three legs",
           "A    /    Recover the geometry     ·     24 points     ·     Allow 120 minutes for all four sheets.")
    e.note("THE CASE    /    Use extra paper for proofs and record your results here.",
           "Take k with 11 elements and O = k[[t]]. A step replaces L by a sublattice M with L/M "
           "one-dimensional over k and killed by t. Use complex geometry and rational cohomology "
           "when asked about components and projectors. State every comparison theorem you use.")
    e.table([150, 118, 130, 128], [
        ("Two steps in rank two", "Endpoints", "Paths per end", "All paths"),
        ("Cyclic quotient", "?", "?", "?"),
        ("Scalar return tL", "1", "?", "?"),
    ])
    e.item("A1", "Restore the table", 8,
           "Count the possible first steps and then the second steps. Identify the fiber of the scalar "
           "return and prove uniqueness of the middle lattice for a cyclic quotient. How many "
           "endpoints occur altogether?", 3)
    e.item("A2", "Split the exceptional class", 8,
           "For the complex two-step resolution the exceptional curve E has self-intersection −2. "
           "Project a class x with x·E = 6 onto its span along the orthogonal space. Verify idempotence. "
           "Why is the calculation sensitive to coefficients? Identify the semismall summand at the point.", 3)
    e.item("A3", "Take a third step in rank three", 8,
           "Count full flags for the scalar return. Then take a quotient with nilpotent N of type (2,1). "
           "Count the flags U inside P with N(V) inside P, N(P) inside U, N(U) = 0. Compare top "
           "component counts over the complex numbers and name the scalar return representation.", 3)

    e.page("A line with six terms", "B    /    Certify the length     ·     26 points")
    e.note("CONVENTION    /    Work over the complex numbers unless a different field is specified.",
           "Write Δ for the signed sum of the six permutation words on 1,2,3, with 123 positive. "
           "Use T = 18Δ. A word ijk denotes a product of three basis vectors. You may use Terracini’s "
           "lemma and the normal form for four general product directions. Use affine cone dimensions.")
    e.item("B1", "Find one missing direction", 8,
           "Count tangent directions at 111, 222 and 333. On the six other words "
           "the tangent at the all-ones product has entries aᵢ + bⱼ + cₖ. Exhibit a "
           "relation and prove their span has dimension five. Does the secant "
           "dimension alone locate T?", 3)
    e.table([111, 83, 83, 83, 83, 83], [
        ("Product", "A", "B", "C", "D", "E"),
        ("Row sets", "1", "2", "13", "3", "23"),
        ("Column sets", "2", "1", "23", "123", "13"),
    ])
    e.item("B2", "Prove the exact tensor rank", 10,
           "The table gives five rectangle indicators on the last two legs. Verify that E − B − D, "
           "A − C + D and A − B are the slices of Δ. For a lower bound use the wedge test. "
           "Each product gives rank at most two and Δ gives the map X → tr(X)I − Xᵀ on 3 by 3 matrices. "
           "Prove both ranks of T, ordinary and border.", 3)
    e.item("B3", "Separate the three ranks", 8,
           "Give the ranks of the alternating projector, each unfolding and the wedge "
           "matrix on T. Reduce Δ and T separately modulo two. Which lower bound fails?", 3)

    e.page("One minor, two errors", "C    /    Keep the integer grids visible     ·     24 points")
    e.note("TWO-ERROR TEST    /    Frobenius norms and base-two logarithms",
           "Write Iᵣ = Z + G + E. Entries of Z are integer multiples of 2⁻ᵇ and those of G are "
           "multiples of 2 to the power q. Assume ‖E‖ ≤ ε√r with ε below one. Let R be the rank of Z and s the "
           "rank of Z + G. Work over the reals in C1 and C2.")
    e.item("C1", "Make one direction imitate three", 8,
           "Let Z have rows (1,4,16), (1/4,1,4) and (1/16,1/4,1). At q = 2 choose the least b "
           "and cancel the two strict triangles using different errors. Compute both ranks and the exact "
           "relative squared error. Explain why replacing 4 by 2 to the power q also changes b.", 4)
    e.item("C2", "Test an unrelated approximation", 8,
           "Use r = 81, q = 5, b = 3 and ε = 1/√2. Derive the integer bound for s. When R ≤ s, "
           "a nonzero order-s minor D of Z + G has log₂ magnitude between q(s − R) − bR and "
           "s log₂(1 + ε√(r/s)). Explain each estimate briefly and give an integer lower bound for R. "
           "Cover the other case too.", 4)
    e.item("C3", "Return to T = 18Δ", 8,
           "Flatten T across the first leg as an integer matrix, with sites one unit apart. Give the "
           "positive Smith factors. At scale two find every nonzero prime loss and check their sum "
           "against the bound 2 ln ‖T‖. How does the stronger bound using ‖T‖/√rank compare?", 4)

    e.page("From a wire to a claim", "D    /    State exactly what travels     ·     26 points")
    e.note("PLACED ARRAYS    /    Use natural logarithms.",
           "Place Δ at A = (0,0), B = (3,0), C = (8,0). "
           "A size-r wire over distance L "
           "has value L ln r. Integral maps at a site cannot raise value. Product values add. "
           "By the pivot lemma all middle slices together send U to a span of dimension at least dim U.")
    e.item("D1", "Price a preparation and an extraction", 8,
           "Prepare Δ with a wire on each short interval. For two copies, testing equality of the "
           "middle indices leaves the wedge matrix of B2 at the ends. Give an inverse and deduce "
           "the geometric value and the value at every odd prime. Where does the inverse fail?", 4)
    e.item("D2", "Close a gap in the rate", 10,
           "A four-copy contraction at two gives 80 unit directions out of 81. Bound the missing "
           "value per copy. Now justify rank at least "
           "3ⁿ/2 for some residue contraction at each n. Explain the lift "
           "and limiting value. Use the pivot lemma and infinitude of the residue field.", 4)
    e.item("D3", "Challenge a generalization", 8,
           "Move B to (3,4). Give the geometric bounds from D1. A reader says that equal cut ranks "
           "force the price of a three-choice shared label and so remove the choice in the arithmetic "
           "tensor curve guide. Evaluate both inferences. State separately what the simultaneous "
           "comparison requires of a law at a prime.", 4)

    e.page("Which fiber contributes?", "A    /    Teacher key     ·     24 points")
    e.note("SCORING    /    Accept equivalent proofs. Mark fields and hypotheses separately.",
           "Carry an arithmetic slip through later parts when the later reasoning is sound. "
           "A finite path count alone cannot establish a rational cohomology decomposition.")
    e.table([150, 118, 130, 128], [
        ("Two steps in rank two", "Endpoints", "Paths per end", "All paths"),
        ("Cyclic quotient", "132", "1", "132"),
        ("Scalar return tL", "1", "12", "12"),
    ])
    e.item("A1", "Lines over the residue field", 8,
           "Each step chooses a line in a two-dimensional reduction, with (121 − 1)/10 = 12 choices. "
           "This gives 144 paths. The scalar return has all lines of L/tL as choices, a projective "
           "line. A cyclic length-two quotient has only its image under t as a submodule of length one. "
           "Thus 144 − 12 = 132 paths have distinct cyclic endpoints, giving 133 endpoints in all.\n"
           "Give two each for the step count, the scalar fiber, uniqueness and the completed table with total.")
    e.item("A2", "The exceptional line", 8,
           "Orthogonality gives P(x) = (x·E)E/(−2) = −3E. It fixes E, so applying P again fixes every "
           "image. Reduction at two makes the self-pairing zero and division fails. For the proper "
           "semismall resolution from a smooth surface the exceptional fiber has dimension one in "
           "codimension two. Its one top class gives one point skyscraper in the shifted pushforward "
           "over the rationals, by the semismall decomposition theorem.\n"
           "Give two each for projection, idempotence, the coefficient issue and the theorem with multiplicity.")
    e.item("A3", "Flags and top components", 8,
           "Choose a line in three dimensions and a line in its quotient, giving 133·12 = 1596. "
           "The full flag variety has one top component by transitivity of the irreducible general "
           "linear group. In type (2,1), either U = im N or P = ker N. Otherwise N(P) would be im N "
           "and force U = im N. The two projective lines meet once, giving 12 + 12 − 1 = 23 flags "
           "and two top components. Geometric Satake identifies the scalar return with the determinant "
           "representation, once.\n"
           "Give two each for full flags, the dichotomy, the overlap and the two component counts with the label.")

    e.page("A dimension and a witness", "B    /    Teacher key     ·     26 points")
    e.item("B1", "One relation among the six words", 8,
           "The tangent at iii has the seven coordinates with at least two i’s. The three lists are "
           "disjoint and give 21 dimensions. On the six residual words take the signed sum by parity. "
           "Each letter in each position occurs once with each sign, so the sum vanishes. Conversely "
           "an annihilator must give opposite weights to any two words sharing a position, since the "
           "corresponding variable is free. These pairs connect the six words, forcing the entire "
           "annihilator from one weight. The contribution is five. Terracini and the general normal "
           "form give affine dimension 26. This proves that a general tensor escapes the fourth secant. "
           "Membership of this particular T needs another test.\n"
           "Give two each for 21, the relation, its uniqueness and the dimension with the limitation.")
    e.table([140, 126, 126, 134], [
        ("Slice", "First row", "Second row", "Third row"),
        ("E − B − D", "0, 0, 0", "0, 0, 1", "0, −1, 0"),
        ("A − C + D", "0, 0, −1", "0, 0, 0", "1, 0, 0"),
        ("A − B", "0, 1, 0", "−1, 0, 0", "0, 0, 0"),
    ])
    e.item("B2", "Five products are necessary and sufficient", 10,
           "The table follows by adding the rectangle indicators. Reading the coefficient of each "
           "rectangle in the three slices gives its first vector, so scaling those vectors by 18 gives "
           "five products for T. A kernel element of the wedge matrix satisfies X = tr(X)I and hence "
           "2 tr(X) = 0, so the kernel is zero. Scaling preserves rank nine. Four products give at "
           "most eight, and the determinant still vanishes on their closure. Both ranks are five.\n"
           "Give three for the slices, one for assembling products and two each for invertibility, "
           "the lower bound and the closure argument.")
    e.item("B3", "Which object is reduced?", 8,
           "Over the complex numbers the projector has rank one. Each cut has rank three because "
           "the three nonzero rows have disjoint supports. The wedge rank is nine. Modulo two, Δ "
           "retains the three cut ranks but the wedge kernel is the scalar line, giving rank eight. "
           "This test now gives only four. T reduces to zero, including its cuts and wedge map. "
           "The normalized alternating projector itself uses division by six.\n"
           "Give two each for the line and cuts, complex wedge rank, reduction of Δ and reduction of T.")

    e.page("How much rank survives?", "C    /    Teacher key     ·     24 points")
    e.note("CHECK THE MATRIX BEING MEASURED",
           "Keep the two ranks separate through C2. A lower bound for the rank of Z + G does not "
           "yet isolate the contribution of Z. C3 uses the same entries in a new two-site format.")
    e.item("C1", "A dyadic approximation", 8,
           "Rows are proportional and nonzero, so R = 1. The corner forces b = 4. Cancel 4,16,4 "
           "above the diagonal with their negatives in G. Put −1/4,−1/16,−1/4 below the diagonal "
           "in E. Z + G is unit lower triangular, so s = 3. The error square is 2/16 + 1/256 = "
           "33/256. Dividing by three gives 11/256. Replacing four by 2 to the power q gives a "
           "bottom left denominator of 2 to the power 2q, so b must grow with q.\n"
           "Give two each for ranks, both errors, the relative square and the denominator budget.")
    e.item("C2", "A minor seen two ways", 8,
           "On the kernel of Z + G the error is the identity. Extend an orthonormal kernel basis. "
           "The squared error is at least 81 − s, so s is at least 41. In a row expansion more than "
           "R rows from Z force dependence. Factoring the integer grids gives the exponent floor for "
           "a nonzero determinant. For the ceiling use the root mean square of singular values and "
           "the norm bound √s + ε√r for the chosen submatrix. Now ε√(r/s) ≤ 1, giving "
           "5s − 8R ≤ s. Thus R ≥ s/2 ≥ 41/2 and R ≥ 21. If R exceeds s this is automatic.\n"
           "Give two each for the kernel, row factors, real estimate and final integer with both cases.")
    e.item("C3", "The original norm pays the bill", 8,
           "One signed unit per row in the primitive array gives a unimodular minor. The remaining "
           "columns can be cleared, giving three factors 18 for T. Equal orders give losses 2 ln 2 "
           "and 4 ln 3 at two and three. The total is ln 324. Six entries of magnitude 18 give "
           "squared norm 1944, so the original bound is ln 1944. The improvement gives ln 648, "
           "still strict. A full minor omits three nonzero entries.\n"
           "Give two each for the Smith list, the losses, the norm and the stronger comparison.")
    e.note("COMMON SLIP", "A simultaneous change of scale and of distance would change the setup of C3. "
           "Here the two matrix sites stay one unit apart.", True)

    e.page("A result and its boundary", "D    /    Teacher key     ·     26 points")
    e.item("D1", "The two wires", 8,
           "Use size three on AB and BC. At B send the pair (i,k) to the vector of entries Δ(i,j,k) "
           "indexed by j. This gives the upper estimate (3 + 5) ln 3. From the two-copy output "
           "Y recover X = (tr Y/2)I − Yᵀ. With the trivial valuation or at an odd prime this is an "
           "integral change. The resulting nine-wire has value 8 ln 9, forcing 8 ln 3 per copy. "
           "At two a unit trace would require division by two, which is not integral.\n"
           "Give two each for the map, upper bound, inverse and lower bound with its limitation.")
    e.item("D2", "Recover a rate without a perfect block", 10,
           "Four copies give at least 2 ln 80 per copy. The gap is at most 2 ln(81/80). The "
           "exercise supplies this finite calculation, which the experiment in 894 reproduces.\n"
           "Over the infinite residue field choose a matrix M of maximum rank r in the span of the "
           "middle slices. Put M in identity-and-zero form. For any slice sum N, the order r + 1 "
           "minors of M + tN vanish for all t when r is below full rank. Their linear coefficients "
           "at the added corners force N(ker M) inside im M. By the pivot lemma the combined image "
           "has dimension at least 3ⁿ − r. Hence 2r ≥ 3ⁿ. Full rank would also suffice.\n"
           "Lift coefficients to the local valuation ring. Project to a minor nonzero in the residue "
           "field and apply its inverse, integral by the adjugate formula. The r-wire gives at least "
           "8 ln 3 − (8 ln 2)/n per copy. The upper bound in D1 gives equality in the limit.\n"
           "Give two each for the finite gap, pencil argument, dimension estimate, lift and limiting value.")
    e.item("D3", "Which claims survive the move?", 8,
           "The endpoints still span the longest edge. Extraction gives 8 ln 3 and preparation gives "
           "(5 + √41) ln 3. The shared label costs their midpoint by the width rule. Equal cuts alone "
           "supply no such rule for Δ. Even an equality for this array could not settle the comparison "
           "of curves built from different admissible prices. At each prime a single law on place and "
           "scale-one functional, with prescribed place marginal, must serve all nonzero integral "
           "arrays and positive scales. Domination holds on its support. The summed budget concerns "
           "expected losses.\n"
           "Give two each for the bounds, the cut objection, the scope of the guide and the common law.")
    e.note("READ AGAIN", "Use 801–830 for A, 831–850 for B, 861–880 for C and 881–900 for D. "
           "Compare the two readings in 899 with the exact assumptions of the placement rules.", True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-three-legs.pdf")
    handout(args.fonts, args.output)
    print(args.output)
