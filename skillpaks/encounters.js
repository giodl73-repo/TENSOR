// Each new example follows a path stop. Integer answers are exact.
// Choice arrays put the key first in source. The encounter shuffles them for play.
const encounters = {
  "F": [
    "A new prime is 11. The curve has 12 points including infinity. What is its trace?",
    0,
    "Start with the size of the field, add one, then subtract the complete point count.",
    "The trace is 11 + 1 − 12 = 0. The local polynomial still remembers 11 in the quadratic term."
  ],
  "T1": [
    "An order has three choices of cloth and four of dye. Each pair has its own price. How many prices specify the whole bilinear rule?",
    12,
    "Make one row per cloth and one column per dye.",
    "There are 3 × 4 = 12 basis pairs. Expanding in both inputs determines every other price. A fixed fee would break the zero-input test."
  ],
  "P1": [
    "Pair each nonzero input modulo 11 with its negative. How many distinct pairs are there?",
    5,
    "Set zero aside. Each remaining input belongs to exactly one pair.",
    "Ten nonzero inputs form five pairs. If each pair supplies two heights, adding the fixed input and infinity gives twelve points."
  ],
  "T2": [
    "The row (3, 2) measures the vector (8, 5). Double the first basis vector and rewrite both objects. What reading should survive?",
    34,
    "Halve the first coordinate of the column. Double the first entry of the row.",
    "The new column is (4, 5) and row is (6, 2). Both readings are 24 + 10 = 34. The two changes cancel in the contraction."
  ],
  "T3": [
    "A matrix has three independent columns and a displayed expansion into four rank-one terms. What lower bound follows from the columns?",
    3,
    "One term contributes at most one dimension to the column space.",
    "The three independent columns force at least three terms. The displayed expansion supplies an upper bound of four."
  ],
  "P2": [
    "For y² = x³ − x at 11, x = 4 gives the square 5. How many heights occur at the opposite input x = −4?",
    0,
    "The cubic is odd. Check whether −1 is a square at a prime that is 3 modulo 4.",
    "Negating the input flips the target. At 11, −1 is a nonsquare, so the opposite target 6 has no roots. A zero target would retain one height."
  ],
  "T4": [
    "A tensor of rank four is approached by tensors of rank at most three. What can you conclude about the approximation error?",
    ["Its infimum is zero and is never attained.", "Some rank-three fit has zero error.", "It has a strictly positive lower bound."],
    "Separate getting arbitrarily close from reaching the target.",
    "Convergence makes the infimum zero. Attaining it with at most three terms would contradict rank four."
  ],
  "T5": [
    "A network cut crosses independent labels with 2, 4 and 3 choices. What upper bound on matrix rank does this cut alone give?",
    24,
    "Index the middle of the matrix factorization by a tuple of labels.",
    "There are 2 × 4 × 3 = 24 tuples. Every column factors through that space. Repeated columns could lower the actual rank."
  ],
  "P3": [
    "For y² = x³ − x at 19, count the points on the completed curve.",
    20,
    "Use nine opposite pairs. Remember both the fixed input and the projective point.",
    "Since 19 is 3 modulo 4, the nine pairs give eighteen heights. Zero adds one and infinity adds one, for twenty."
  ],
  "T6": [
    "Three sites share one four-choice label. An equilateral triangle has side 3. What is the half-perimeter times log₂ of the number of choices?",
    9,
    "The perimeter is 9 and a four-choice label carries two bits.",
    "The value is (9/2) × 2 = 9. A one-versus-two cut still sees only four independent columns."
  ],
  "T7": [
    "A proof allows a number of summands with log₂(count)/n tending to zero. Which count meets that test?",
    ["n³", "2ⁿ", "2 raised to n/2"],
    "Divide the base-two logarithm of each candidate by n.",
    "For n³ the ratio is 3 log₂(n)/n, tending to zero. The other two ratios stay at 1 and 1/2. A failed test only blocks this argument."
  ],
  "P4": [
    "A leading q multiplies a product whose powers are all multiples of four. What is the coefficient of q⁵⁹?",
    0,
    "Reduce 59 modulo four and compare with the exponents after the shift.",
    "Every possible exponent is 1 modulo 4. Since 59 is 3 modulo 4 the coefficient vanishes, independently of any curve count."
  ],
  "L1": [
    "At 17 = 1² + 4² the trace is twice an odd coordinate. The complete point count is divisible by eight. Which trace survives?",
    2,
    "The candidates are 2 and −2. Subtract each from 18.",
    "Trace 2 gives 16 points, while −2 gives 20. Only 16 is divisible by eight. The norm supplies the magnitude and the count selects its sign."
  ],
  "L2": [
    "A signed sum assigns weight −3 to the term with v = 2. Its partner v = −2 has the same parity and the same other data. What is the combined weight?",
    -6,
    "Changing v to −v preserves the parity sign.",
    "Each term contributes −3, so the pair contributes −6. The two signs of v reinforce each other."
  ],
  "L3": [
    "For trace 2 and determinant 17, what is the second power sum of the two roots?",
    -30,
    "Squaring their sum introduces two mixed products. Remove both.",
    "The power sum is 2² − 2 × 17 = −30. The coefficient of T² in the reciprocal instead subtracts one product, giving −13."
  ],
  "L4": [
    "A two-dimensional plane has scalar negative inertia and zero monodromy. How many directions survive inertia and the kernel test in its tensor square?",
    4,
    "Multiply the signs before taking fixed vectors.",
    "The two minus signs give a plus on all four basis pairs. The zero arrow kills no directions. Taking invariants first would discard the whole input."
  ],
  "L5": [
    "A wave records the total of the local signs on each return. Which change must leave those totals unchanged?",
    ["Relabel two places of the same degree, carrying their entire sign histories with them.", "Reverse exactly one nonzero sign on the first return.", "Delete a single degree-one place of sign +1."],
    "Ask which operation is a permutation of the summands on every return.",
    "Relabeling preserves all sums. A polynomial encoding those totals cannot by itself tell which equal-degree place supplied which history."
  ],
  "L6": [
    "An itinerary of bundle modifications is complete. Which comparison supplies the Frobenius closure for a shtuka?",
    ["The endpoint with the initial bundle pulled back by parameter Frobenius", "Two arbitrary points in a single fiber", "The ranks of the initial and final bundles alone"],
    "Distinguish the local modification from the condition that closes the itinerary.",
    "The closure identifies the endpoint with a Frobenius pullback. Using a correspondence theorem also requires the specified global function field and its hypotheses."
  ],
  "L7": [
    "For each of a thousand examples a different functional satisfies the desired inequality. What is still missing from a claim about one shared functional?",
    ["A single choice working for every example and scale in scope", "One choice per example in the same table", "A larger finite table with the same freedom to choose"],
    "Check whether the existential choice is made before or after the examples are specified.",
    "One witness per case does not give a common witness. Even a large sample would leave the universal range to justify."
  ],
  "L8": [
    "For the twist with m = 21, at which prime may you use the comparison away from 2m directly?",
    ["11", "7", "3"],
    "Factor 42. Every prime dividing it needs separate treatment.",
    "Since 42 = 2 × 3 × 7, the comparison applies at 11. The missing local factors still need their own analysis."
  ],
  "A1": [
    "A smooth elliptic fiber at 11 has trace zero. What is the coefficient of T² in its local denominator?",
    11,
    "A good fiber retains both directions, even when their traces cancel.",
    "The denominator is 1 + 11T². A cuspidal bad fiber can have denominator 1 despite the same numerical subtraction."
  ],
  "A2": [
    "For the squarefree twist m = 15, choose the signed representative d = ±15 congruent to 1 modulo four.",
    -15,
    "Compute the remainder after dividing each sign by four.",
    "−15 = 1 − 16. This representative leaves the sign unramified at two, while the odd prime divisors three and five ramify."
  ],
  "A3": [
    "For this family with odd squarefree m, the conductor is 32m². What conductor do you predict at m = 7?",
    1568,
    "The unchanged contribution at two is 32. Seven is charged twice.",
    "32 × 49 = 1568. The ramified quadratic sign loses a two-dimensional good plane at seven."
  ],
  "A4": [
    "At two distinct good primes 7 and 17, the traces are 0 and 2. What is the coefficient at 7² × 17²?",
    91,
    "At each square use a² − p, then multiply the two answers.",
    "The square coefficients are −7 and 4 − 17 = −13. The indices are coprime, so their product is 91."
  ],
  "A5": [
    "For integers congruent to 3 modulo 10, the allowed frequencies are j/10. Which amplitude comes from the normalized residue class?",
    ["1/10", "3/10", "10"],
    "Count the allowed residues in one full period.",
    "One residue among ten gives amplitude 1/10. The choice of residue affects the phase, leaving the amplitude alone."
  ],
  "A6": [
    "An elliptic completion pairs s with 2 − s. What real number is the center of this reflection?",
    1,
    "Solve s = 2 − s.",
    "Twice the center is 2. A negative sign in the functional equation forces vanishing at this fixed point."
  ],
  "A7": [
    "In the odd squarefree twist family, positive signs occur for 1 and 3 modulo eight. What sign occurs for m = 85?",
    -1,
    "Remove ten full groups of eight.",
    "85 leaves 5, so the sign is −1. Reflection forces a central zero, while the exact order needs more information."
  ],
  "A8": [
    "The functional equation has sign +1. A separate calculation proves the central value is zero. What is the least possible order for this zero?",
    2,
    "Reflect the Taylor expansion about the center.",
    "Only even powers can occur. With constant term zero, the first possible nonzero term has degree two. The true order may be higher."
  ],
  "G1": [
    "In the infinity chart over seven the equation at t = 0 is v² = 2. How many rational points are added?",
    2,
    "Try both signs of 3 modulo seven.",
    "Both 3 and −3 square to 2. The two roots are distinct, so this chart contributes two rational points at infinity."
  ],
  "G2": [
    "For a smooth degree-six model over seven, reduce (5 + 3/x + 6/x² + 2/x³)y modulo the two charts. What coefficient of y/x² survives?",
    6,
    "In this model the exponents −1 and −2 form the gap between the two charts.",
    "The outer terms extend over the charts. The two surviving coefficients are 3 and 6. Splitting infinity would leave this gap unchanged."
  ],
  "G3": [
    "Two proposed Frobenius matrices are transposes and have different second columns. Which experiment can distinguish them?",
    ["Track the image of the second basis class.", "Compare their traces.", "Compare their determinants."],
    "Transposition preserves the characteristic polynomial.",
    "In the column convention the action on the second class gives the second column. A trace match alone can conceal the wrong map."
  ],
  "G4": [
    "A return exchanges the two roots of a cover. What is the trace on the sign line after five returns?",
    -1,
    "A swap has order two. Five is odd.",
    "Five swaps still exchange the labels. The sign line contributes −1, canceling the constant line’s +1, in agreement with zero fixed labels."
  ],
  "G5": [
    "On the middle cohomology of a smooth elliptic curve at seven, Frobenius has trace zero and determinant seven. How many points lie over the quadratic extension?",
    64,
    "Find the second power trace and subtract it from 7² + 1.",
    "The second trace is 0² − 14 = −14, so the count is 50 + 14 = 64. The cohomological identification justifies using the matrix for this curve."
  ],
  "G6": [
    "A deleted rational stalk has sign −1. By how much does the sign sum change on the third return? Give the new sum minus the old.",
    1,
    "Remove the third power of the deleted sign.",
    "The old contribution is (−1)³ = −1. Removing it increases the sum by one. The change would have the opposite sign on an even return."
  ],
  "G7": [
    "Four roots have first power sum 2 and second power sum −4. What is the coefficient of T² in the product of their factors (1 − root × T)?",
    4,
    "The square of the first sum contains the second sum plus twice the unordered pair sum.",
    "The pair sum is (2² − (−4))/2 = 4. The second power sum by itself is a different measurement."
  ],
  "G8": [
    "The outer cohomology groups vanish and the stalk sum is −4 on every return. Which middle determinant has the required power traces?",
    ["(1 − T)⁴", "(1 + T)⁴", "1 − 4T"],
    "The middle sign reverses the stalk sum. Test the proposed roots on the second return too.",
    "The power traces are all 4. Four copies of the root 1 give precisely this sequence. A single root 4 would give 16 on the second return."
  ],
  "S1": [
    "At seven, how many index-49 sublattices in rank two have cyclic quotient?",
    56,
    "Choose one of eight first steps, then avoid the single return.",
    "There are 8 × 7 = 56 nonreturning paths with distinct endpoints. The scalar lattice adds just one more endpoint of a different type."
  ],
  "S2": [
    "For p = 5, adjacency value τ = 3 and central scalar d = 1, what is the second cyclic value?",
    3,
    "Remove all p + 1 immediate returns from τ².",
    "9 − 6 = 3. The all-index value is 9 − 5 = 4 because it keeps the scalar lattice once."
  ],
  "S3": [
    "A normalized spherical denominator is 1 − 3X + 2X². What do the spherical measurements determine?",
    ["The unordered pair {1, 2}", "A preferred first entry 1 and second entry 2", "The unordered pair {−1, −2}"],
    "Read off the sum and product. Ask what swapping the entries changes.",
    "The sum is 3 and the product is 2. All symmetric measurements are unchanged by swapping the two entries."
  ],
  "S4": [
    "At seven with adjacency value 4, a normalized Whittaker function has zero backward term at the boundary. What first forward value do you get?",
    ["4/7", "4/8", "7/4"],
    "Seven equal terms survive. In the compact average there would be eight.",
    "The boundary equation is 7w₁ = 4. The compact coefficient would be 4/8 because all eight neighbors contribute there."
  ],
  "S5": [
    "At level eleven, the lower-left entry is 33. What real width does 11/gcd(11, 33²) give?",
    1,
    "Decide whether 11 divides 33.",
    "The greatest common divisor is 11, so the width is one. The corresponding finite mass is one as well."
  ],
  "S6": [
    "A normalized level-eleven eigenform has a₂ = −2 and a₅ = 1. What is its coefficient at 40?",
    0,
    "First use a₄ = a₂² − 2. Then a₈ = a₂a₄ − 2a₂. Use coprimality with 5 last.",
    "a₄ = 2 and a₈ = −4 + 4 = 0. Since 40 = 8 × 5 the coefficient is 0 × 1 = 0."
  ],
  "S7": [
    "In a three-dimensional vector space over a field of size nine, how many lines through the origin are there?",
    91,
    "Divide the number of nonzero vectors by the number of nonzero vectors per line.",
    "(9³ − 1)/(9 − 1) = 81 + 9 + 1 = 91. This orbit count is distinct from a normalization multiplier."
  ],
  "S8": [
    "Replace both roots α, β by −α, −β. What happens to the symmetric-square roots?",
    ["All three stay unchanged.", "Only the middle one changes sign.", "All three change sign."],
    "List α², αβ and β² before and after.",
    "Each product has two minus signs, so all three roots survive unchanged. A local match like this does not decide global cuspidality."
  ],
  "C1": [
    "Over a field of size seven, recording each endpoint only once loses how many two-step paths in rank two?",
    7,
    "At the scalar return the intermediate choice is a projective line with eight points.",
    "Eight distinct intermediate lattices become one record at the scalar return. The other endpoints keep a unique intermediate lattice, so the loss is seven."
  ],
  "C2": [
    "Over the rationals, a class meets E in 6 and E meets itself in −2. What coefficient of E does the one-dimensional orthogonal projector return?",
    -3,
    "Divide the intersection with E by the self-intersection of E.",
    "The coefficient is 6/(−2) = −3. This division would fail over the field with two elements."
  ],
  "C3": [
    "Two projective lines over a field of size seven share exactly one rational point. How many rational points are in their union?",
    15,
    "Each line contains eight points. Correct for the overlap.",
    "8 + 8 − 1 = 15. The two geometric top components and the fifteen rational points answer different questions."
  ],
  "C4": [
    "A wedge flattening has rank nine. Each product contributes at most two. What lower bound on the number of products follows?",
    5,
    "Four products could supply at most eight.",
    "Round 9/2 up to five. This obstruction gives a lower bound. Equality requires a separate construction."
  ],
  "C5": [
    "An eight-choice wire has endpoints at 0 and 2. Slide the second endpoint to 5. How many extra bits does the distance-weighted value gain?",
    9,
    "Multiply the increase in distance by log₂(8).",
    "The distance increases by three and each unit costs three bits, so the value increases by nine. A fresh wire with equality contraction realizes the move."
  ],
  "C6": [
    "For r = 60 and ε² = 1/2 the good block has rank at least 30. With q = 3, b = 2 and binary logarithmic correction 1, what lower bound does 30(q − 1)/(q + b) give for the approximation itself?",
    12,
    "The good block and the approximation are different matrices. Keep the numerator and denominator separate.",
    "30 × 2/5 = 12. Reporting 30 for the approximation would transfer the stronger estimate to the wrong object."
  ],
  "C7": [
    "A matrix has Smith factors 1 and 10. What is the largest Smith factor of its tensor square?",
    100,
    "Multiply all pairs and check the divisibility order.",
    "The list 1, 10, 10, 100 is already a divisibility chain. At both two and five its orders are 0, 1, 1, 2."
  ],
  "C8": [
    "Multiply the alternating generator by five. At scale three, what is the increase in the local loss at five, in units of ln 5?",
    3,
    "The valuation of the scalar at five is one. The increment uses the scale, independently of site distance.",
    "The increase is 3 ln 5. All other prime losses are unchanged. The nonzero scalar also leaves the complex tensor rank alone."
  ],
  "R1": [
    "There are 8 points over the base field and 32 over the quadratic extension. How many new degree-two orbits appear?",
    12,
    "Remove every base point first. Each new orbit contains two points.",
    "There are 24 new points, hence twelve orbits of length two. The orbit count and the number of new points play different roles."
  ],
  "R2": [
    "A function has a pole of order four. Removing three reciprocal factors multiplies it by three factors with simple zeros there. What is the new signed order, with poles negative?",
    -1,
    "Orders add under multiplication. Begin at −4.",
    "−4 + 3 = −1, so a simple pole remains. Each individual zero cancels one order of the original pole."
  ],
  "R3": [
    "At an unramified prime, a separable cubic has exactly one root in the residue field. What is the trace on the sum-zero plane of the three roots?",
    0,
    "Start from the permutation trace, then remove the constant line.",
    "One fixed root gives permutation trace one. Removing the constant line gives zero. The other two roots are exchanged."
  ],
  "R4": [
    "At 59 the representation counts for the two quadratic forms are 4 and 0. What trace does the half-difference rule assign?",
    2,
    "Subtract the second count from the first, then divide by two.",
    "(4 − 0)/2 = 2. The division compensates for the paired generators in the counting rule."
  ],
  "R5": [
    "An involution acts by +1 and −1 on a basis. In the third tensor power, how many basis words are fixed?",
    4,
    "A fixed word has an even number of negative entries.",
    "There is one word with zero negative signs and three with two. Keeping only the positive line first would retain a single word."
  ],
  "R6": [
    "At norm 25 two weight-one geometric roots have sum 10 and product 25. What is their unitary trace?",
    2,
    "Divide each geometric root by the square root of the norm.",
    "The normalized sum is 10/5 = 2, and the product becomes one. Applying the rank-two first Hecke multiplier 5 recovers 10."
  ],
  "R7": [
    "A proposed isolated mass is 5/2. What is the smallest number of factors that makes its falling product negative?",
    4,
    "List 5/2, 3/2, 1/2, … and count the first negative factor too.",
    "The fourth factor is −1/2. This rejects the mass only under a justified nonnegativity condition for these same products."
  ],
  "R8": [
    "At a good prime p = 7, take curve trace zero and a cubic swap. The quartic denominator starts 1 + 14T². What is the coefficient of T² in its reciprocal?",
    -14,
    "The coefficient of T is zero. The two quadratic coefficients must cancel.",
    "The reciprocal begins 1 − 14T². The curve’s quadratic power trace is 0² − 2 × 7 = −14, while the prime-square curve coefficient alone is −7."
  ],
  "U1": [
    "At 41 a curve has 1,664 points over the quadratic extension. Its base trace is negative. What is the base count?",
    52,
    "Subtract the quadratic count from 42². Choose the sign of the square root before finding the count.",
    "The difference is 100. A negative trace means −10, so 42 minus the trace gives 52. Ignoring the sign also admits the count 32."
  ],
  "U2": [
    "A pair of sign lines each carries −1. Take the tensor product of both and the dual of the first. What scalar acts on this line?",
    -1,
    "The dual carries the inverse scalar. Count all three factors.",
    "Each inverse is still −1. Two factors give +1 and the third gives −1. A count of paths into the line would be a different number."
  ],
  "U3": [
    "At 193 the cubic has no root. Its permutation plane times a curve gives trace −14. How many points are on that curve over the base field?",
    180,
    "A three-cycle fixes no letters. Remove the constant line, then divide the observation by the plane trace.",
    "The plane trace is 0 − 1 = −1. The recovered trace is 14. This gives 194 − 14 = 180 points. The same division would fail at a swap."
  ],
  "U4": [
    "Over the field of thirteen elements the frame equation is c¹³ = 3c for c nonzero. How many Frobenius orbits do the geometric solutions form?",
    4,
    "There are twelve roots. Find the multiplicative order of three modulo thirteen.",
    "The powers of three are 3, 9, 1. Each orbit has length three under multiplication by three. The twelve distinct roots form four orbits."
  ],
  "U5": [
    "Over the field of thirteen elements the Legendre convolution at 5 sums to 2. The element −1 is a square and 5 is a nonsquare. How many curve points are there at the reciprocal parameter?",
    12,
    "First find the original count as 14 plus the signed grid sum. Inversion twists the trace by the sign of five.",
    "The original count is 16 and the trace is −2. The reciprocal is eight. Its trace is 2, giving 12 points with infinity."
  ],
  "U6": [
    "On the units modulo eight, the prime transforms through 59 are E = 16, A = −2, B = −2 and AB = −4. The target 7 has signs +,−,−,+. How many primes land there?",
    4,
    "Form the signed sum and divide by four.",
    "The projection is (16 + 2 + 2 − 4)/4 = 4. They are 7, 23, 31 and 47. Two contributes nothing to these transforms."
  ],
  "U7": [
    "A projected prime sum has one quarter of a divergent logarithm plus a bounded error. What follows?",
    ["The class has infinitely many primes.","Every four consecutive primes include one from the class.","The unweighted count is always exactly one quarter."],
    "A finite set of primes has bounded sum as the exponent approaches one.",
    "The sum diverges, ruling out a last prime. The coefficient controls a limiting weighted share. It gives no schedule for individual primes."
  ],
  "U8": [
    "A binary sum tensor gains one bit on the separating cut. The vertical pairs sit six units tall and eight apart. How much more does it cost than the repeated tensor?",
    4,
    "Subtract the height from the rectangle’s diagonal.",
    "The diagonal is ten. The extra price is 10 − 6 = 4. The full prices are 12 and 16. Crossing the pairs would make the difference invisible."
  ],
  "U9": [
    "Take nine copies of diag(1,U,V,W). Keep exponent triples with each entry strictly greater than one sixth of nine. How many exponent cells survive?",
    20,
    "Allocate two copies to each variable. Distribute the other three among four symbols, including 1.",
    "The loose counts are four nonnegative integers summing to three. Placing three dividers gives 6 choose 3 = 20 patterns. Each pattern can contain many different words."
  ],
  "U10": [
    "The lists [−2,−2,3] and [−3,2,2] supply all nine pairwise products. How many entries equal 6 when multiplicities are kept?",
    4,
    "Count the products from the negative entries and from the positive entries separately.",
    "There are two choices of −2 paired with −3, and two choices of 2 paired with 3. A set of distinct products would show 6 only once."
  ],
  "U11": [
    "A place p is a bit. The rule demands w = p and x = true. Which strategy can always win?",
    ["Choose w and x after seeing p.","Fix w first and choose x after p.","Fix w and x before seeing p."],
    "Whatever w you commit to in advance, try the other place.",
    "The response x can be fixed, but w must follow p. This is a local solution for each place. It supplies no single shared witness."
  ],
  "U12": [
    "A P reading is −14 on calibration 14. A V reading is +44 on calibration 44. Among d = 1, −11, 5 and −55, what is d?",
    -11,
    "P gives the parity and V gives the exponent of five. Divide by the calibrations first.",
    "Parity is odd. The positive V ratio switches off the factor five. Only the −11 factor remains. The result uses the four-label assumption."
  ],
  "V1": [
    "Over the rationals a step sends (x, y) to (x − 2y, y). Starting at (5, 3), what is the first coordinate after six steps?",
    -31,
    "Check whether the height ever changes.",
    "The height stays three, so each step subtracts six from the first coordinate. The sixth reading is 5 − 6 × 6 = −31."
  ],
  "V2": [
    "A map T sends (x, y) to (−x + 5y, −y) over the rationals. What is the dimension of the space where T acts by −1?",
    1,
    "Solve T(v) = −v, leaving both coordinates free until the equations decide them.",
    "The second coordinates already agree. The first coordinates require 5y = 0, leaving one free coordinate x. The scalar map −I would leave two."
  ],
  "V3": [
    "A lift of 1 for a quotient by the horizontal axis has the form (a, 1). The generator sends (x, y) to (x + 7y, y). Over the rationals, which lift could be the value of an equivariant section?",
    ["No lift works.","The lift with a = −7.","The lift with a = 0."],
    "The generator fixes 1 in the quotient. Compare a lift with its own image.",
    "The first coordinate would have to satisfy a + 7 = a. Taking a = −7 lands at zero, but zero differs from the chosen first coordinate."
  ],
  "V4": [
    "Let s(x, y) = (x + 6y, −y) and P(x, y) = (x, 0) over the rationals. What is the first coordinate of the average of P and sPs⁻¹ applied to (1, 3)?",
    10,
    "Apply s twice to see why it is its own inverse.",
    "The two outputs are (1, 0) and (19, 0). The middle projection deletes the height before the last application of s. Averaging gives (10, 0)."
  ],
  "V5": [
    "A generator of order six acts by a primitive sixth root z on a complex source line and by z⁴ on the target. What integer scalar does it induce on maps from source to target?",
    -1,
    "Multiply the target scalar by the inverse source scalar. What is z³?",
    "The scalar is z⁴z⁻¹ = z³. It has order two, so it equals −1. No nonzero map between these lines commutes with the generator."
  ],
  "V6": [
    "A complex representation of the symmetry group S₃ of a triangle has traces (8, 0, −1) on identity, swap and turn. How many copies of the standard plane occur?",
    3,
    "Use the plane row (2, 0, −1) and class sizes 1, 3, 2.",
    "The inner product is (16 + 0 + 2)/6 = 3. The remaining two dimensions have row (2, 0, 2), the trivial and sign lines."
  ],
  "V7": [
    "A separable cubic irreducible over the rationals has square discriminant. How many elements of its Galois group move all three roots?",
    2,
    "The action is transitive and every permutation is even.",
    "The only transitive subgroup inside A₃ is A₃ itself. Its two nonidentity elements are the turns, each with no fixed root."
  ],
  "V8": [
    "Away from the discriminant a polynomial has factor degrees 1, 2, 2, 4. What is the trace of the square of Frobenius on the complex permutation space after the global constant line is removed?",
    4,
    "Only cycles whose lengths divide two contribute fixed letters.",
    "The singleton and both pairs contribute 1 + 2 + 2 = 5 fixed letters. The four-cycle squares to two pairs. Subtract one constant direction to obtain trace 4."
  ],
  "V9": [
    "Two complex characters on a known S₃ quotient agree at the identity and on the swaps. Which extra unramified observation always suffices to compare their complete tables?",
    ["A turn.","A different swap.","A second identity."],
    "Compare the plane with the sum of the trivial and sign lines.",
    "The rows (2, 0, −1) and (2, 0, 2) agree on both sampled classes. A turn fills the remaining class and distinguishes this pair. The common quotient tells us there are exactly three classes."
  ],
  "V10": [
    "Over the field with two elements let s(x, y) = (x + y, y). How many vectors, including zero, does the generator fix?",
    2,
    "Solve the first coordinate equation modulo two.",
    "The condition is y = 0. Both choices of x work. The identity fixes four vectors, although both maps have trace zero."
  ],
  "V11": [
    "A complex operator has upper triangular matrix with diagonal 1, 1, −1, 1, −1. On its semisimplification, what is the dimension of the fixed space for the cyclic group it generates?",
    3,
    "Each successive coordinate quotient is one line. Which lines are trivial?",
    "All three +1 lines become separate fixed summands. A nonzero entry above the diagonal in the original action could tie some of those lines into a larger block."
  ],
  "V12": [
    "Two finite-dimensional complex actions of one group have equal traces on every group element. Without a splitting assumption what conclusion holds in general?",
    ["Their semisimplifications are isomorphic.","Their original fixed spaces have equal dimension.","Every extension in either action splits."],
    "Try the identity and a nonzero shear for the infinite cyclic group.",
    "Trace adds across a filtration, and the characteristic-zero character criterion applies to the semisimple sums. A shear and the identity have the same two trivial pieces and different fixed dimensions."
  ],
  "W1": [
    "The tide gauge gives 376. How many base-five places agree with 1 before the first disagreement?",
    3,
    "Test the depth of the difference, starting with the units digit.",
    "The gap is 375 = 3 · 125. It is divisible by 5³ and fails divisibility by 5⁴. Three places agree."
  ],
  "W2": [
    "The lock accepts a root of X² = 11 modulo 25 that reduces to 1 modulo 5. Enter the least nonnegative root on that branch.",
    6,
    "Write the input as 1 + 5t. What equation for t remains after division by five?",
    "The gap is −10 + 10t + 25t². We need −2 + 2t ≡ 0 modulo five, giving t = 1. The input 6 has square 36."
  ],
  "W3": [
    "At the tide house π² = 5. In the quadratic extension obtained by adjoining π to the 5-adic numbers, what is the norm of 2 + 3π?",
    -41,
    "Multiply by the conjugate with π replaced by −π.",
    "The product is 4 − 9 · 5 = −41. The sign survives even though its valuation alone would say only that this is a unit."
  ],
  "W4": [
    "The foundry owns an order of index three in the full ring of integers. Its discriminant is −207. What is the field discriminant?",
    -23,
    "Count the change of basis on the two sides of the trace matrix.",
    "The determinant of the trace pairing changes by the square of the index. Dividing −207 by nine gives −23. At three, factorization in the smaller order could mislead."
  ],
  "W5": [
    "A local Galois extension has lower group orders 6, 3, 3, 1 starting at index zero. What is the different exponent upstairs?",
    9,
    "Sum the group orders minus one. Include both occurrences of the group of order three.",
    "The nonzero terms are 5, 2 and 2. The trivial group contributes zero and every later group remains trivial."
  ],
  "W6": [
    "A line and its inverse character are both nontrivial on inertia. What survives in their tensor product?",
    [
      "One fixed line.",
      "No fixed vector except zero.",
      "Two independent fixed lines."
    ],
    "Multiply the two character values on the same inertia element.",
    "The two scalars multiply to one, so the entire one-dimensional tensor product survives. Tensoring the original fixed spaces would give zero."
  ],
  "W7": [
    "The bell sounds on the first visible digit. For u = 15 and v = 22, what is the least nonnegative residue of (uv − 1)/7 modulo 7?",
    5,
    "Both units equal 1 modulo 7. Add the coefficients on the next digit.",
    "The coefficients are 2 and 3. Their sum is 5. Directly, 15 · 22 − 1 = 329 and 329/7 = 47 ≡ 5 modulo seven."
  ],
  "W8": [
    "An unramified cubic at five uses arithmetic Frobenius F. What exponent in {0,1,2} represents the image of 3/625?",
    2,
    "Write the denominator as a power of five, then reduce the signed valuation.",
    "The depth is −4, so the exponent is 2 modulo three. Multiplying the input by 5³ preserves this class."
  ],
  "W9": [
    "In an unramified extension of degree five the arithmetic generator is F. The map sends a uniformizer to F⁻¹. What exponent of F from 0 through 4 labels an input of depth −3?",
    3,
    "Apply the change of generator to the signed valuation before reducing.",
    "Negating −3 gives 3. The arithmetic convention would give 2. These labels disagree even though the kernels coincide."
  ],
  "W10": [
    "Evaluate the square sign modulo seven on the positive generator 19/2 of a rational fractional ideal. Enter 1 or −1.",
    -1,
    "Use the inverse of 2 modulo seven. The nonzero squares are 1, 2 and 4.",
    "The residue is 5 · 4 ≡ 6, which is a nonsquare. Forgetting the real condition would merge that residue with 1 and lose this sign."
  ],
  "W11": [
    "For the character of discriminant −7 a program gives −1 on the diagonal −1. Which follow-up best distinguishes a missing real sign from a missing rule at seven?",
    [
      "Try the positive diagonal 3.",
      "Repeat the diagonal −1.",
      "Try the positive diagonal 2."
    ],
    "Choose a positive input whose residue at seven is a nonsquare.",
    "At 3 the real sign is +1 and the factor at seven is −1, so a missing rule at seven gives −1 while a missing real sign gives +1. At 2 both factors are positive."
  ],
  "W12": [
    "Follow powers of the generator 4 in the growing three-adic subgroup. A generator exponent is 7 modulo 9. What is its lift modulo 27 with new ternary digit one?",
    16,
    "Change the exponent by one copy of the previous modulus.",
    "The lifts are 7, 16 and 25. Choose 7 + 9. These numbers describe powers of a fixed generator. Its action on a root is another power calculation."
  ]
};
