"""Build the Volume XI written defense and its separate teacher key."""

from check_synthesis import check_exam
from exam_pages import Exam, options


def handout(fonts, output):
    check_exam()
    e = Exam(fonts, output, "XI", 1100, "Defend the probes",
             "Choose two measurements and defend a prediction at a new prime",
             imprint="Gio Della-Libera    /    TENSOR    ·    CC BY-NC 4.0")
    e.page("Defend the probes",
           "A    /    Read an incomplete archive     ·     24 points     ·     Allow 120 minutes for all four sheets.")
    e.note("THE CASE    /    Show the intermediate steps. Use extra paper for proofs.",
           "The label d is 1 or 5. The equation is y² = x³ − d²x. At p = 53 the archive gives 2,720 points "
           "over the quadratic extension, including infinity. The base count for d = 1 is 40. The number "
           "5 is a nonsquare here. Write a = p + 1 minus the base count.")
    e.item("A1", "Recover the missing records", 8,
           "Use the two Frobenius roots with product 53 to recover both possible values of a. Match each "
           "label to its base count. Predict both counts over the extension of degree three. Could any "
           "additional even-degree count at this prime identify the label?", 4)
    e.item("A2", "Test the cubic instrument", 8,
           "The cubic X³ − X − 1 has exactly one root modulo 53. On triples of sum zero, Frobenius permutes "
           "coordinates as it permutes the three roots. Find the two eigenvalues on this plane. Pair each "
           "with both curve roots to form four products z. Compute the product of 1 − zT over them. Does "
           "keeping this whole polynomial recover the sign?", 4)
    e.item("A3", "Move to a marked line", 8,
           "Over the field of eleven elements, mark 1 and infinity. Add the point 5 and subtract the point 2. "
           "Find the multiplier u by evaluating the monic quotient at the finite mark. For the nonzero "
           "geometric solutions of c¹¹ = uc, give the first return degree and the number of orbits. "
           "Which part of your answer would a count of fixed points after a single step miss?", 3)

    e.page("The missing mixtures",
           "B    /    From a geometric sign to a prime filter     ·     24 points")
    e.note("SQUARE-ROOT COVER    /    Work in the field of eleven elements for B1.",
           "Use the square character χ with χ(0) = 0. The sign contribution for the cover z² = 1 − x "
           "is f(x) = χ(1 − x), including zero at the branch point. The table gives every input needed.")
    e.table([56] + [47]*10, [
        ("x", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"),
        ("f(x)", "0", "−1", "1", "−1", "−1", "−1", "1", "1", "1", "−1"),
    ])
    e.item("B1", "Invert a parameter", 8,
           "Sum f(x)f(7/x) over all nonzero x. Derive the sign relating this sum to the point count "
           "on y² = x(x − 1)(x − 7). Include infinity. Use the square class of 7 to predict the count "
           "when the parameter is replaced by its reciprocal.", 3)
    e.item("B2", "Unmix twelve records", 8,
           "Every record has two signs s and t. On the same twelve records the sums of s, t and st "
           "are −2, 4 and 2. Recover all four multiplicities. Prove the formula for at least one of "
           "them. Explain why knowing the first two sums alone would be insufficient.", 3)
    e.item("B3", "Force a new prime", 8,
           "On the units modulo five choose ψ(2) = i. To isolate primes congruent to 3, give the four "
           "weights on the logarithms for the powers of ψ from zero to three. Assume the three "
           "nonprincipal logarithms and the higher-power errors stay bounded as real σ decreases to one. "
           "Identify the divergent term and state the density conclusion with its convention.", 3)

    e.page("The price of a cut",
           "C    /    A change of placement and a common choice     ·     26 points")
    e.note("TWO BINARY SUPPORTS    /    Use the subgroup formula of lessons 1052–1058.",
           "Each of R = (x,y,x,y) and S = (x,y,x,x+y) has one term for each pair of bits. Use addition "
           "modulo two. The positions are A,B,C,D. For each cut the cost in bits is the base-two logarithm "
           "of its flattening rank. Use the normalized Gaussian prices from the seminar.")
    e.item("C1", "Find the invisible difference", 10,
           "Give the ranks on AC against BD. Place A,C on one vertical edge and B,D on the other, "
           "with width 15 and height 8. Price R and S, then move AC and BD to the two diagonals. "
           "Explain the equality or inequality in each layout. May a new placement change the "
           "algebraic rank of a fixed cut?", 4)
    e.item("C2", "Count words inside a cell", 8,
           "For six copies of diag(1,U,V), keep cells whose U and V exponents each exceed one quarter "
           "of six. Check the strict margin log(6/5) − log(2)/4 without decimals. How many cells "
           "survive? Compute the rank at (2,2) and the sum of all retained ranks.", 4)
    e.item("C3", "Check the order of choice", 8,
           "For a Boolean place p, a global bit w and a local bit x, suppose the only condition is "
           "w = p. Compare choosing w and x before p, choosing w before p and x after, and choosing "
           "both after p. Give a witness or a contradiction for each. Name a concrete missing "
           "ingredient before this example could give an arithmetic comparison.", 3)

    e.page("Two purchases and a forecast",
           "D    /    Make a prediction before the examiner reveals the count     ·     26 points")
    e.note("THE FINAL FILE    /    The four rows for sale use a single hidden label.",
           "For the curve in A use d = (−11)ᵘ 5ᵛ with bits u,v. The signs s,t test −11 and 5 for squares. "
           "Let b be one less than the root count of X³ − X − 1. The reading is a × sᵘtᵛ × b.")
    e.table([75, 127, 101, 50, 50, 123], [
        ("Prime", "Base trace a", "Cubic roots", "s", "t", "Access"),
        ("53", "14", "1", "+", "−", "For sale"),
        ("233", "26", "0", "−", "−", "For sale"),
        ("349", "−10", "0", "−", "+", "For sale"),
        ("409", "−6", "0", "−", "+", "For sale"),
        ("593", "−46", "3", "−", "−", "Sealed"),
    ])
    e.item("D1", "Choose before reading D2", 8,
           "Calibrate the four purchases using d = 1. Name every pair that guarantees identification. "
           "Prove that one purchase cannot suffice. Explain the two signs as actions on geometric roots.", 2)
    e.item("D2", "Seal your prediction", 10,
           "Readings at 233 and 349 are +26 and −10. Find d. Predict the reading, point count "
           "and tensor denominator at 593, where the plane action is trivial. Commit to all five coefficients.", 3)
    e.item("D3", "How often would it work?", 8,
           "Justify the calibration test. Use primes in progressions to find the Dirichlet density "
           "of primes separating 1 and −11. What would a Lean proof of local arithmetic leave open?", 2)

    e.page("The lost sign",
           "A    /    Teacher key     ·     24 points     ·     Give students only sheets 1–4.")
    e.note("MARKING    /    Reward a consistent method after a carried error.",
           "In D collect each prediction before revealing the count. An arithmetic error carried through "
           "a valid inference costs the calculation marks once. Require reasons for claims of uniqueness "
           "or impossibility. Accept equivalent conventions when all signs and variables are declared.")
    e.item("A1", "Recover the missing records", 8,
           "The sum of the squared roots is a² − 2p. Thus 2,720 = 54² − a², giving a² = 196. "
           "For label 1 the count 40 gives trace 14. The nonsquare twist 5 gives −14 and count 68. "
           "Both Frobenius roots change sign together. No even power can separate the labels.\n"
           "The degree-three power sum is a³ − 3pa, equal to 518 and −518. Subtract from "
           "53³ + 1 = 148,878 to get 148,360 and 149,396 respectively.\n"
           "Give two each for the inversion, assignment, cubic counts and even-power argument.")
    e.item("A2", "Test the cubic instrument", 8,
           "With one fixed root the other two are exchanged. The permutation on triples has two "
           "positive eigenvalues and one negative. Removing the constant line leaves 1 and −1.\n"
           "Write α, β for the curve roots. The products are α, −α, β, −β. Pair opposite terms "
           "to get (1 − α²T²)(1 − β²T²). The middle coefficient is −(196 − 106) = −90. "
           "The leading term is 2,809T⁴. Negating the two roots permutes the same four products, "
           "so even this whole polynomial fails to recover the sign.\n"
           "Give two each for the plane, product list, polynomial and explanation.")
    e.item("A3", "Move to a marked line", 8,
           "The multiplier is (1 − 5)/(1 − 2) = 4. The ten roots of c¹⁰ = 4 are distinct since "
           "the derivative is nonzero there. Frobenius acts by multiplication by four. Its successive "
           "multipliers modulo eleven are 4, 5, 9, 3 and 1. Every orbit has length five, so there "
           "are two orbits. A single step fixes no root, which does not determine the cycle lengths.\n"
           "Give two each for the marked ratio, order, orbits and limitation.")

    e.note("REVISIT", "Use 1001–1003 to separate the two traces, 1008–1010 to change the probe "
           "and 1013–1020 for returns on a marked line. Have students predict the first fixed points "
           "after replacing the multiplier four by its inverse.", True)

    e.page("The recovered weights",
           "B    /    Teacher key     ·     24 points")
    e.item("B1", "Invert a parameter", 8,
           "For x from 1 to 10 the second inputs 7/x are 7, 9, 6, 10, 8, 3, 1, 5, 2, 4. "
           "The products are 0, −1, −1, 1, −1, −1, 0, −1, −1, 1. Their sum is −4.\n"
           "Multiplication by x² changes the argument of the combined character to "
           "−x(x − 1)(x − 7). The missing x = 0 contributes zero to the character sum. "
           "Since χ(−1) = −1 the count including infinity is 12 − (−4) = 16. "
           "The substitution x = 7u multiplies the reciprocal cubic by 7³. Its sign is negative, "
           "so at the inverse 8 the trace is +4 and the count is eight.\n"
           "Give two each for the products, field sign, projective count and inverse test.")
    e.item("B2", "Unmix twelve records", 8,
           "For signs a,b the product (1 + as)(1 + bt) is four at (s,t) = (a,b) and zero "
           "elsewhere. Thus the count is (12 − 2a + 4b + 2ab)/4. Use the order below.\n"
           "Moving one entry from each matching-sign cell to the two opposite-sign cells keeps "
           "both individual sums fixed but lowers the product sum by four.\n"
           "Give three for the selector, three for the counts and two for a genuine ambiguity.")
    e.table([170, 89, 89, 89, 89], [
        ("Signs", "(+, +)", "(−, +)", "(+, −)", "(−, −)"),
        ("Recorded mixture", "4", "4", "1", "3"),
        ("Same first two sums", "3", "5", "2", "2"),
    ])
    e.item("B3", "Force a new prime", 8,
           "As 3 = 2³ modulo five, ψ(3) = −i. The weights are 1, i, −1, −i divided by four. "
           "Only the principal logarithm diverges. It contributes one quarter of log(1/(σ − 1)) "
           "up to bounded error. The limiting share of the prime sums weighted by p to the power "
           "−σ is 1/4. A finite set could only give a bounded sum. This proves infinitude. "
           "A limit of unweighted counting proportions needs a further argument.\n"
           "Give two each for the weights, main term, density convention and infinitude.")

    e.note("REVISIT", "Use 1021–1030 for the sign line and 1031–1050 for the character filters. "
           "Try 1096 for another mixture and ask for an impossible report.", True)

    e.page("Which operation changed?",
           "C    /    Teacher key     ·     26 points")
    e.item("C1", "Find the invisible difference", 10,
           "Both supports have four words. AC takes two values. BD takes two for R and four for S. "
           "The products of projection sizes divided by four give ranks one and two. The single-site "
           "cuts have identical ranks, as do both other pair cuts.\n"
           "For R, each of two repeated pairs contributes its length eight, giving 16. "
           "For S the extra bit on AC against BD contributes the length of the projected "
           "separation interval after averaging. This is the diagonal minus the height, 17 − 8 = 9. "
           "The price is 25. With crossing pairs, each repeated pair costs 17. A straight cut cannot "
           "strictly separate intersecting segments, so the extra bit is invisible. Both prices are 34. "
           "Moving a site changes geometric weights, while the matrix of a named flattening stays fixed.\n"
           "Give two each for the ranks, vertical prices, diagonal prices, separation and invariance.")
    e.item("C2", "Count words inside a cell", 8,
           "Multiply the margin by four and exponentiate. The test is 6⁴ > 2 × 5⁴, or 1,296 > 1,250. "
           "Each exponent is at least two. After assigning two of each symbol, the two free positions "
           "give six count patterns. The diagonal words at (2,2) have multiplicities 2,2,2, "
           "giving rank 6!/(2!)³ = 90. Across the six cells the sum is 260.\n"
           "Give two each for the margin, cell count, central rank and total.")
    e.table([124, 128, 150, 124], [
        ("Exponents", "Cells", "Rank per cell", "Contribution"),
        ("(2,2)", "1", "90", "90"),
        ("(2,3), (3,2)", "2", "60", "120"),
        ("(2,4), (4,2)", "2", "15", "30"),
        ("(3,3)", "1", "20", "20"),
    ])
    e.item("C3", "Check the order of choice", 8,
           "Either strategy fixing w first fails. Choose the opposite p, which defeats any x. "
           "Once p is known, w = p and x = false work. The model has no arithmetic places, "
           "shared representation or matching Satake data. It tests the order of the choices.\n"
           "Give two for each justified outcome and two for one specified missing ingredient.")

    e.page("The sealed count",
           "D    /    Teacher key     ·     26 points")
    e.note("REVEAL AFTER D2", "The direct census at 593 finds 548 points. Ask for a comparison with the "
           "written forecast. Keep the argument for identifying one of four labels separate from the "
           "argument giving infinitely many useful primes.", True)
    e.item("D1", "Choose before reading D2", 8,
           "The calibrations in order are 0, −26, 10 and 6. At 53 the plane erases the sign. "
           "At 233 the parity u + v is tested, while 349 and 409 both test u. Buy 233 and "
           "either 349 or 409. Their two signs recover u and v, since multiplying the ratios "
           "gives the v sign. A single purchase has at most two possible outputs on four labels.\n"
           "Raising a chosen root A of −11 to the pth power multiplies it by (−11) raised "
           "to (p − 1)/2. This is s. The root of 5 gives t in the same way.\n"
           "Give two each for calibration, both pairs, minimality and the geometric signs.")
    e.item("D2", "Seal your prediction", 10,
           "Both ratios are negative. Thus u = 1 and v = 0. The label is −11. At 593 the reference "
           "trace −46 becomes 46 and the plane has trace two. Expect 92 and count 594 − 46 = 548. "
           "The cubic roots are 47, 65 and 481. The predicted denominator is the square of "
           "1 − 46T + 593T². Expanding gives 1 − 92T + 3,302T² − 54,556T³ + 351,649T⁴.\n"
           "Give two each for ratios, label, observation, count and polynomial.")
    e.item("D3", "How often would it work?", 8,
           "For p equal to 3 modulo 4, x and −x cancel in the curve character sum. For 1 modulo 4 "
           "the four rational points killed by two force the count to be divisible by four, so the trace "
           "is 2 modulo 4. The plane trace is nonzero for even permutations exactly. The alternating "
           "product of root differences has square −23, so this means p is a square modulo 23 by reciprocity.\n"
           "Distinguishing 1 from −11 also requires p nonsquare modulo 11. All four units modulo five work. "
           "Thus 1 × 11 × 5 × 4 = 220 of 1,760 unit classes modulo 5,060 work. The progression theorem "
           "gives Dirichlet density 1/8. Local calculations in Lean alone cannot establish this density.\n"
           "Give two each for curve, cubic, class count and density with a clear proof boundary.")
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-probes.pdf")
    handout(args.fonts, args.output)
    print(args.output)
