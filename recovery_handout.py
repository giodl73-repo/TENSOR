"""Build the cumulative Volume XII examination and teacher key."""

from check_recovery import check_exam
from exam_pages import Exam, options


def handout(fonts, output):
    check_exam()
    e = Exam(fonts, output, "XII", 1200, "Defend the reconstruction",
             "Choose a measurement, recover a character and defend the hypotheses",
             imprint="Gio Della-Libera    /    TENSOR    ·    CC BY-NC 4.0")
    e.page("Defend the reconstruction",
           "A    /    A hidden coupling     ·     24 points     ·     Allow 120 minutes for the four sheets.")
    e.note("THE CASE    /    Show your working. Use extra paper for proofs.",
           "An integer acts on a complex plane by powers of a generator. The supplier offers "
           "A(x, y) = (2x, 2y) and B(x, y) = (2x − 3y, 2y). A report stores traces of powers. "
           "You may request one additional measurement. Explain each prediction before checking it.")
    e.item("A1", "Audit the log", 8,
           "For each positive integer n, find a formula for B applied n times. Prove the inductive "
           "step. State the two traces at n = 4 and explain whether checking every positive "
           "exponent would identify the supplier.", 4)
    e.item("A2", "Choose a measurement", 8,
           "First assume you know the axes. Give one separating input and both outputs. Now suppose "
           "the supplier chooses unknown axes. Give a second test independent of the basis. Prove "
           "its invariance under an invertible change of coordinates.", 4)
    e.item("A3", "Recover what you can", 8,
           "Use the horizontal line and the quotient by that line. Describe the semisimplification "
           "of each action. Could lifting one nonzero quotient vector into an eigenvector split B? "
           "Justify your answer for every lift.", 4)

    e.page("Parts for a triangle",
           "B    /    A finite group     ·     24 points     ·     Use complex coefficients throughout.")
    e.note("THE REPORT",
           "A device carries an action of all six permutations of three letters. On the identity, "
           "a swap and a three-cycle its traces are (9, −1, 0), in that order. The three available "
           "simple parts are the trivial line, the sign line and the plane of coordinate sum zero.")
    e.item("B1", "Rebuild the device", 8,
           "Derive the plane row by counting fixed letters. State the class sizes. Recover each "
           "multiplicity by a weighted character pairing and check that all nine dimensions are used.", 4)
    e.item("B2", "Predict before restricting", 8,
           "Predict the fixed dimension for a chosen mirror, for the rotations and for the full group. "
           "Identify which simple parts contribute to each. Do the first two fixed subspaces "
           "together span the device? Give a dimension calculation.", 4)
    e.item("B3", "Find the bad premise", 8,
           "A script samples the identity and all three swaps. Compare the report with (9, −1, 3). "
           "Verify that this second row is a genuine character. In a Lean proof requiring an "
           "eligible observation for every class, which input is missing? Supply a repair.", 4)

    e.page("A new cubic",
           "C    /    From primes to classes     ·     26 points     ·     Use arithmetic Frobenius.")
    e.note("THE EXTENSION",
           "Use f(X) = X³ − 4X − 1 over the rationals. Recall disc(X³ + aX + b) = −4a³ − 27b². "
           "You may use transitivity, the sign criterion and Chebotarev’s theorem.")
    e.table([94, 229, 203], [
        ["Prime", "All roots modulo the prime", "One trace report"],
        ["3", "none", "0"],
        ["7", "3", "−1"],
        ["37", "21, 24, 29", "9"],
    ])
    e.item("C1", "Identify the group", 8,
           "Prove irreducibility and determine the Galois group of the splitting field. Why is "
           "each prime in the table eligible for the distinct-root test?", 3)
    e.item("C2", "Use all three reports", 8,
           "Find the cycles and det(I − tP) for each action P on the sum-zero plane. Does the trace "
           "column identify the device in B among actions through this quotient? Justify.", 3)
    e.item("C3", "Take away the table", 10,
           "Compare two continuous complex actions of the absolute Galois group of the rationals "
           "with finite images. Give a proof of isomorphism from equal traces outside finitely many "
           "primes. Explain why these three primes alone need not cover the new comparison.", 3)

    e.page("The coefficient challenge",
           "D    /    A referee changes the field     ·     26 points     ·     Keep the group of order two.")
    e.note("THE TWO MODELS",
           "Over the rationals let the generator act by R(x, y) = (x + 3y, −y). L is the standard "
           "integer lattice. M has basis u = (1, 0) and v = (−3, 2). Reduce each lattice in its own "
           "basis, using the specified prime.")
    e.item("D1", "Distinguish the lattices", 8,
           "Prove that M is stable and compute its index in L. Compare the fixed dimensions on L/2L "
           "and M/2M. Give a nonzero class of M/2M whose image in L/2L vanishes.", 4)
    e.item("D2", "Check the polynomial claim", 8,
           "Identify the simple factors in the two binary reductions and compute the characteristic "
           "polynomial at both group elements. Are the actions isomorphic? Would the original "
           "inclusion give an isomorphism after reduction modulo five?", 4)
    e.item("D3", "Challenge even a split report", 10,
           "Over the field of seven elements, compare eight trivial lines with one trivial line plus "
           "seven sign lines. Check every ordinary trace. Use a characteristic polynomial or a fixed "
           "dimension to decide isomorphism. Repair the claim that equal traces always identify "
           "split representations of this group.", 4)

    e.page("The extra measurement",
           "A    /    Teacher key     ·     24 points     ·     Give students only sheets 1–4.")
    e.note("MARKING PRINCIPLE",
           "An explicit counterexample can rule out an implication. To claim that an instrument "
           "always works, students must explain why it separates the alternatives under every "
           "allowed change of coordinates.")
    e.item("A1", "Audit the log", 8,
           "Write b(n) for the upper-right entry of the nth power. The diagonal entries are both "
           "2 to the power n. The formula b(n) = −3n times 2 to the power (n − 1) starts at −3. "
           "One more application gives b(n+1) = 2b(n) − 3 times 2 to the power n, exactly the "
           "formula at n + 1. Thus the first output is 2 to the power n times x plus b(n)y. "
           "The second output is 2 to the power n times y. Both traces are 32 at n = 4 and "
           "coincide at every positive exponent.\n"
           "Give 3 for the formula, 3 for induction and 2 for both trace conclusions.")
    e.item("A2", "Choose a measurement", 8,
           "The input (0, 1) gives (0, 2) for A and (−3, 2) for B. With hidden axes compare the "
           "eigenspaces for 2. For A the dimension is two. For B the condition −3y = 0 leaves "
           "one dimension. If F intertwines the two actions and Ax = 2x then B(Fx) = F(Ax) = 2Fx. "
           "An invertible F and its inverse transport the two eigenspaces bijectively. The unequal "
           "dimensions rule this out.\n"
           "Give 2 for the input and outputs, 3 for the dimensions and 3 for invariance.")
    e.item("A3", "Recover what you can", 8,
           "On the horizontal subspace each generator acts by 2. The quotient is the height "
           "coordinate, also multiplied by 2. Both semisimplifications are two copies of that "
           "line. For any nonzero quotient value t, every lift (a, t) has first coordinate "
           "2a − 3t after applying B. This can never equal 2a. There is no equivariant splitting.\n"
           "Give 3 for the two layers, 2 for the direct sums and 3 for handling all lifts.")

    e.page("The reconstructed action", "B    /    Teacher key     ·     24 points")
    e.item("B1", "Rebuild the device", 8,
           "The permutation action has fixed-letter row (3, 1, 0). Remove the constant line to "
           "get (2, 0, −1). The class sizes are (1, 3, 2). The trivial, sign and plane probes "
           "therefore give (9 − 3)/6 = 1, (9 + 3)/6 = 2 and (18 − 0)/6 = 3. The dimension "
           "check gives 1 + 2 + 6 = 9.\n"
           "Give 2 for the plane, 1 for sizes, 4 for weighted probes and 1 for the dimension.")
    e.table([130, 132, 132, 132], [
        ["Subgroup", "Trivial lines", "Sign lines", "From planes"],
        ["One mirror", "1", "0", "3"],
        ["Rotations", "1", "2", "0"],
        ["Full group", "1", "0", "0"],
    ])
    e.item("B2", "Predict before restricting", 8,
           "Average the character on the mirror subgroup to obtain (9 − 1)/2 = 4, and on the "
           "rotations to obtain (9 + 0 + 0)/3 = 3. The full group fixes one line. The mirror "
           "and the turns generate the full group, so the two fixed spaces meet in that one "
           "line. The dimension of their sum is 4 + 3 − 1 = 6. They do not span the nine "
           "dimensions.\n"
           "Give 3 for the ranks, 2 for identifying contributors and 3 for the intersection and sum.")
    e.item("B3", "Find the bad premise", 8,
           "For the new row the numbers of trivial, sign and plane parts are (9 − 3 + 6)/6 = 2, "
           "(9 + 3 + 6)/6 = 3 and (18 − 6)/6 = 2. This direct sum realizes the character. The "
           "sample sees the same four values in either model, but the cover premise fails at "
           "the turn class. Include either three-cycle. Its readings are 0 and 3.\n"
           "Give 3 for the counts, 2 for the false positive and 3 for naming and repairing the missing premise.")

    e.page("From a prime to a class", "C    /    Teacher key     ·     26 points")
    e.item("C1", "Identify the group", 8,
           "The candidates 1 and −1 give −4 and 2. With no rational root the cubic is irreducible. "
           "The discriminant is 256 − 27 = 229, strictly between 15 squared and 16 squared. "
           "Transitivity forces a factor of three in the order. The nonsquare discriminant "
           "forces an odd permutation, hence a factor of two. The group embeds in the six "
           "permutations, so all occur. None of 3, 7, 37 divides 229.\n"
           "Give 2 for irreducibility, 2 for the discriminant, 3 for the order proof and 1 for good primes.")
    e.table([84, 127, 160, 155], [
        ["Prime", "Degrees", "Plane polynomial", "Report class"],
        ["3", "3", "1 + t + t²", "turn"],
        ["7", "1, 2", "1 − t²", "swap"],
        ["37", "1, 1, 1", "(1 − t)²", "identity"],
    ])
    e.item("C2", "Use all three reports", 8,
           "Multiply one factor 1 minus t to the orbit length for each orbit, then divide by "
           "1 − t. In class order the reported traces are (9, −1, 0). They agree with B and "
           "the three classes exhaust this common finite quotient. The finite complex character "
           "theorem proves isomorphism there and on pullback.\n"
           "Give 3 for types, 3 for polynomials and 2 for coverage with the conclusion.")
    e.item("C3", "Take away the table", 10,
           "The paired map has finite image and open normal kernel. Its fixed field gives a single "
           "finite Galois extension. Exclude its ramified primes and the finite exception set. "
           "Every conjugacy class has positive Chebotarev density, so each has an eligible prime. "
           "Equality there extends by conjugation to every class. Complex characters recover "
           "multiplicities, and averaging gives complete reducibility. A common isomorphism pulls "
           "back to the absolute group. Three old primes need not meet every class of this new image.\n"
           "Give 2 each for the field, density, class transfer, reconstruction and sample warning.")

    e.page("What survives reduction", "D    /    Teacher key     ·     26 points")
    e.item("D1", "Distinguish the lattices", 8,
           "R fixes u and negates v. The two columns have determinant 2, so the stable lattice M "
           "has index two. In L coordinates modulo two the result is (x + y, y). Its fixed "
           "dimension is one. In M coordinates both eigenvalues reduce to 1 and the action is "
           "the identity, with fixed dimension two. The class of u + v = (−2, 2) is nonzero "
           "modulo 2M since its M coordinates are (1, 1), but it vanishes modulo 2L.\n"
           "Give 2 for stability and index, 4 for the reductions and 2 for the kernel witness.")
    e.item("D2", "Check the polynomial claim", 8,
           "The horizontal line and height quotient of the shear are both trivial. The identity "
           "already splits into two trivial lines. At both elements the characteristic polynomial "
           "is (X − 1)² in each model. The fixed dimensions disprove isomorphism. Modulo five "
           "the basis determinant 2 is a unit. The inclusion induces an invertible intertwiner, "
           "so the reductions are isomorphic there.\n"
           "Give 2 each for the layers, polynomial equality, binary comparison and reduction at five.")
    e.item("D3", "Challenge even a split report", 10,
           "Both identity traces are 8, giving residue 1. The generator traces are 8 and "
           "1 − 7 = −6, also both 1. The first action fixes eight dimensions, the second just "
           "one. Thus they differ even though both split. The generator polynomials are "
           "(X − 1) to the eighth power and (X − 1) times the seventh power of (X + 1).\n"
           "One repair keeps the group and uses complex coefficients. A second stays over the "
           "field of seven elements and bounds both dimensions below seven. Then adding and "
           "subtracting the identity and generator traces, followed by division by two, determines "
           "both multiplicities as residues. Each now has a unique allowed integer representative.\n"
           "Give 3 for the traces, 3 for a separating measurement and 4 for a justified repair.")
    e.note("FINAL DEFENSE",
           "For full credit, require a reason the proposed repair works. Accept other sufficient "
           "hypotheses with a proof. A single additional successful sample need not certify a claim "
           "for a new quotient.", warm=True)
    e.save()


if __name__ == "__main__":
    args = options(__doc__, "defend-the-reconstruction.pdf")
    handout(args.fonts, args.output)
