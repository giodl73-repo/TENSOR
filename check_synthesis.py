"""Worked examples and counterexamples for Volume XI. All checks run offline."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, factorial, gcd, log, pi, prod, sqrt
import cmath

from check_research import (cubic_roots, eta_product, field_factor, modular_factor,
                            prime_count, reciprocal)
from check_seminar import recount
from check_twists import character


def seminar(check):
    counts = [(prime_count(p), prime_count(p, -11)) for p in (5, 7, 13, 17, 29, 37)]
    check(1001, counts[:4] == [(8, 8), (8, 8), (8, 20), (16, 20)] and
          recount(13, 3) == [2216, 2180], "2,198 − 2,216 = −18")
    tr = [17**i+1-(prime_count(17) if i == 1 else recount(17, i)[0]) for i in range(1, 4)]
    check(1002, tr == [2, -30, -94] and tr[-1]*2-tr[-2]*17 == 322 and
          126-recount(5, 3)[0] == 22, "2(−94) + 510 = 322")
    f = eta_product([4, 4, 8, 8], 37)
    check(1003, all(p+1-f[p]*character([11], p) == prime_count(p, -11)
                    for p in (5, 7, 13, 17, 29, 37)) and counts[-1] == (40, 40),
          "38 − (−2) = 40")
    check(1004, all(abs(1 + 7**(-1j*k*pi/log(7))) < 1e-12 for k in (-3, -1, 1, 3))
          and 1 + Q(1, 7) == Q(8, 7), "2 log 7")
    steps = (-3, -3 + 3, -3 + 3 - 1)
    check(1005, steps == (-3, 0, -1) and (-1)**(steps[-1]-steps[0]) == 1,
          "−3 → 0 → −1")
    lines = {(x*k % 17, y*k % 17) for x, y in product(range(17), repeat=2)
             if x or y for k in [pow(x or y, -1, 17)]}
    check(1006, len(lines) == 18 and tr[1]+17 == -13 and f[13]**2-13 == 23,
          "36 − 13 = 23")
    check(1007, all((t-2*t, 2*t*t) == (-t, (-t)*(-2*t)) for t in range(-6, 7))
          and all((t*t, z) == (z*z, z) for t in range(-6, 7) for z in [t, -t]),
          "determinant is −2t")
    check(1008, cubic_roots(17) == [5] and field_factor(17) == [1, 0, 30, 0, 289]
          and (abs(3)+abs(1)+abs(4))//2 == 4, "1 + 30T² + 289T⁴")
    allowed = [set("U"), set("V")]
    check(1009, all(allowed) and not set.intersection(*allowed)
          and all((-x)**3-c*(-x) == -(x**3-c*x) for x in range(5) for c in (1, 121)),
          "empty intersection")
    check(1010, counts[4] == (40, 20) and field_factor(29) == [1, -10, 71, -290, 841]
          and field_factor(13) == [1, 6, 23, 78, 169] and
          modular_factor(13, -6, -1) == [1, -6, 23, -78, 169],
          "1 − 6T + 23T² − 78T³ + 169T⁴")


def marked_lines(check):
    def ratio(a, b, p=5):
        return a * pow(b, -1, p) % p

    def poly_roots(p, n, b, c):
        return [x for x in range(p) if (x**n + b*x + c) % p == 0]

    check(1011, ratio(-2, -3) == ratio(-4, -1) == 4
          and all(c != 1 or c*4 % 5 != 1 for c in range(1, 5)), "2/3 = 4")
    pairs = Counter(ratio(a, b) for a, b in product(range(1, 5), repeat=2))
    check(1012, pairs == {k: 4 for k in range(1, 5)}
          and {ratio(x, y, 7) for x, y in [(3, 5), (6, 3), (4, 2)]} == {2},
          "six possible nonzero ratios")
    check(1013, (-2)*(-3) % 5 == 1 and ratio((-1)**3, (-4)**2) == 4
          and ratio(-2, -3) == 4, "class is (1,4)")
    check(1014, not any(poly_roots(5, n, b, c) for n, b, c in
                        [(2, 0, 2), (2, 1, 1), (2, 1, 2), (3, 1, 1)])
          and [(t**3+t+1) % 5 for t in range(5)] == [1, 3, 1, 1, 4],
          "1, 3, 1, 1, 4")
    chi = {pow(2, k, 5): 1j**k for k in range(4)}
    check(1015, all(chi[a*b % 5] == chi[a]*chi[b] for a, b in product(chi, repeat=2))
          and -chi[3] == 1j and chi[3]**2 == -1, "1/i = −i")
    cases = [Counter(len(poly_roots(5, 2, b, c)) for b in range(5)) for c in (2, 1)]
    check(1016, cases == [{0: 3, 2: 2}, {0: 2, 1: 2, 2: 1}],
          "two repeated-root polynomials")
    # Expand the Euler product up to degree two, including repeated linear factors.
    linear = list(chi.values())
    pairs = sum(x*y for i, x in enumerate(linear) for y in linear[i:])
    irreducible = sum(chi[c] for c in chi for b in range(5) if not poly_roots(5, 2, b, c))
    check(1017, pairs + irreducible == 0 and sum(linear) == 0 and
          [sum(1 for a in product(range(5), repeat=n) if a[0]) for n in range(1, 4)]
          == [4, 20, 100], "4, 20 and 100")

    def trace(q, u, n):
        return sum(x*pow(u, n, q) % q == x for x in range(1, q))

    check(1018, [[trace(5, u, n) for n in range(1, 5)] for u in [2, 4]]
          == [[0, 0, 0, 4], [0, 4, 0, 4]], "0, 4, 0, 4")
    check(1019, all(trace(5, 2, n) == sum(x**n for x in chi.values()) for n in range(1, 9))
          and Counter(x*x for x in linear) == {1: 2, -1: 2}, "fixed space is two-dimensional")
    values = [ratio(m*m+1, (m-a)**2, 7) for a in (2, 4) for m in (1, 0)]
    check(1020, values == [2, 2, 1, 4] and not poly_roots(7, 2, 0, 1)
          and [trace(7, 2, r) for r in (1, 2, 3)] == [0, 0, 6] and trace(7, 1, 1) == 6,
          "1/16 = 4")


def grid(p, t):
    """Sum along all ordered factorizations, including the branch contribution."""
    return [character([p], 1-x) * character([p], 1-y)
            for x, y in product(range(1, p), repeat=2) if x*y % p == t]


def legendre_count(p, t, degree=1):
    from check_geometry import ClassroomField
    return ClassroomField(p, degree).count((0, t, -1-t, 1))


def product_fibers(check):
    from check_geometry import ClassroomField

    roots = [ClassroomField(5, r) for r in (1, 2)]
    check(1021, [k.squares[k.constant(2)] for k in roots] == [0, 2]
          and [character([7], u)**3 for u in [3, 4]] == [-1, 1], "1 + 1 = 2")
    f = [character([5], 1-x) for x in range(1, 5)]
    check(1022, f == [0, 1, -1, -1] and
          [sum((z*z+x-2) % 5 == 0 for z in range(5)) for x in range(1, 5)] == [2, 1, 2, 0],
          "1, 0, 1, −1")
    five = [sum(grid(5, t)) for t in range(1, 5)]
    check(1023, five == [-1, 2, -2, 2] and grid(5, 4) == [0, 1, 1, 0], "C(4) = 2")
    check(1024, legendre_count(5, 2) == 8 and legendre_count(7, 3) == 4
          and [x*(x-1)*(x-3) % 7 for x in range(7)] == [0, 0, 5, 0, 5, 5, 6],
          "a₃ = 8 − 4 = 4")
    check(1025, [legendre_count(p, 1, 2) for p in (5, 7)] == [25, 49] and
          26-(1-2*5) == 35, "26 − (−9) = 35")
    check(1026, [sum(grid(5, 2)), -sum(grid(5, 2)), sum((-1)**k*v
          for k, v in enumerate([-1, 3, 5]))] == [2, -2, 1], "−3 + 5 = 2")
    check(1027, all(legendre_count(p, t) == p+1-character([p], t) *
          (p+1-legendre_count(p, pow(t, -1, p))) for p in (5, 7, 11, 13)
          for t in range(2, p)) and legendre_count(13, 7) == 20, "14 + 6 = 20")
    check(1028, [legendre_count(7, t, r) for r in (2, 3) for t in (3, 5)]
          == [48, 48, 364, 324] and legendre_count(5, 2, 2) == 32, "364 and 324")

    def transform(values, k):
        return sum(1j**(j*k)*values[pow(2, j, 5)-1] for j in range(4))

    check(1029, [transform(f, k) for k in range(4)] == [-1, 1+2j, -1, 1-2j]
          and all(transform(five, k) == transform(f, k)**2 for k in range(4)), "−3 + 4i")
    check(1030, all(sum(grid(p, t)) == character([p], -1)*(legendre_count(p, t)-p-1)
          for p in (5, 7, 11, 13, 17, 19) for t in range(1, p)) and
          grid(13, 2) == [0, 0, -1, -1, -1, 1, -1, -1, 1, -1, -1, -1], "C(2) = −6")


def unit_coefficients(f):
    return [sum(f[pow(2, j, 5)-1]*1j**(j*k) for j in range(4)) for k in range(4)]


def unit_product(f, g):
    return [sum(f[x-1]*g[y-1] for x, y in product(range(1, 5), repeat=2) if x*y % 5 == t)
            for t in range(1, 5)]


def power_weights(bound, modulus):
    from check_research import primes
    extras = Counter()
    for p in primes(bound):
        if gcd(p, modulus) != 1:
            continue
        k = 2
        while p**k <= bound:
            extras[p**k % modulus] += Q(1, k)
            k += 1
    return extras


def unit_filters(check):
    from check_research import primes
    f = [0, 1, -1, -1]
    g = list(reversed(f))
    check(1031, unit_coefficients(f) == [-1, 1+2j, -1, 1-2j] and
          unit_coefficients([0, 2, 0, 0]) == [2, 2j, -2, -2j], "f(2) = 1")
    check(1032, f != g and unit_product(f, f) == unit_product(g, g) == [-1, 2, -2, 2]
          and unit_product([0, 0, 1, 0], [0, 0, 1, 0]) == [0, 0, 0, 1], "−1,2,−2,2")
    probe = [2, 1, 0, 0]
    check(1033, unit_coefficients(unit_product(probe, f))[1] == 5j and
          unit_product([1, 1, 0, 0], [1, -1, -1, 1]) == [0]*4, "5i/(2 + i) = 1 + 2i")

    def norm(x):
        return sum(abs(v)**2 for v in x)

    check(1034, all(norm(x) <= norm(unit_product(probe, x)) <= 9*norm(x)
          for x in product(range(-2, 3), repeat=4)) and
          [abs(z) for z in unit_coefficients([3, 1, 0, 0])] == [4, sqrt(10), 2, sqrt(10)],
          "0.06/2 = 0.03")
    check(1035, unit_coefficients([2, 7, 1, 4])[::2] == [14, -2] and
          unit_coefficients([10, 7, 1, 8])[::2] == unit_coefficients([9, 4, 4, 9])[::2]
          == [26, 10], "18 and 8")
    vals = [sum(range(k, 11, 5)) for k in range(1, 5)]
    check(1036, unit_coefficients(vals) == [40, -6-2j, 0, -6+2j] and
          sum(range(1, 11))-sum(vals) == 15, "(40 − 4)/4 = 9")
    chi = (0, 1, 1j, -1j, -1)
    check(1037, all(chi[n % 5] == chi[p]*chi[(n//p) % 5] for p in (2, 3)
          for n in range(p, 90, p)), "−1 − i·i = 0")

    def counts(m, n):
        return Counter(p % m for p in primes(n) if p % m)

    check(1038, all(unit_coefficients(list(map(counts(5, n).__getitem__, range(1, 5)))) == s
          for n, s in [(36, [10, 0, -2, 0]), (40, [11, 1j, -3, -1j]),
                       (50, [14, 1+1j, -4, 1-1j])]), "14,1 + i,−4,1 − i")
    check(1039, power_weights(30, 5)[2] == Q(1, 3) and power_weights(50, 5)[4] == Q(3, 2)
          and 3+Q(1, 2)+Q(1, 3)+Q(1, 4) == Q(49, 12), "49/12")
    check(1040, [counts(8, 47)[k] for k in (1, 3, 5, 7)] == [2, 4, 4, 4]
          and power_weights(47, 8) == {1: 1, 3: Q(1, 3)}, "14,−2,−2,−2")


def progressions(check):
    from check_research import primes
    check(1041, [p for p in primes(20) if p % 5 == 2] == [2, 7, 17]
          and 6.30 < 100**(-0.1)/0.1 < 6.32, "1/4 + 1/49 + 1/289")
    rows = [[1, 1j, -1j, -1, 0], [1, -1, -1, 1, 0], [1, -1j, 1j, -1, 0]]
    check(1042, [max(abs(sum(row[:i])) for i in range(1, 6)) for row in rows]
          == [sqrt(2), 1, sqrt(2)] and sqrt(2)/101 < 0.015, "√2/101")

    def block(row, n, s=1, step=1):
        return sum(Q(k, (n+i*step)**s) for i, k in enumerate(row))

    check(1043, block(rows[1], 1) == Q(5, 12) and all(block(rows[1], n, s) > 0
          for n in range(1, 301, 5) for s in [1, 2, 3]), "5/12")
    parts = ([1, 0, 0, -1], [0, 1, -1, 0])
    check(1044, [[block(r, 1, s) for r in parts] for s in (1, 2)] ==
          [[Q(3, 4), Q(1, 6)], [Q(15, 16), Q(5, 36)]], "15/16 + (5/36)i")
    check(1045, all(sum(gcd(n, m) == 1 for n in range(m)) == 4 for m in [5, 10])
          and Q(4, 10)/Q(4, 5) == Q(1, 2), "tends to 1/2")
    # Compare two finite approximations to the logarithm away from the endpoint.
    chi = [0, 1, 1j, -1j, -1]
    roots = [chi[p % 5]/p**2 for p in primes(100)]
    j = sum(z**r/r for r in range(1, 25) for z in roots)
    check(1046, abs(j-cmath.log(prod(1/(1-z) for z in roots))) < 1e-14 and
          abs(cmath.exp(2j*pi)-1) < 1e-14, "crossing is t = 1/2")
    check(1047, sum(Q(1, n*(n-1)) for n in range(2, 101)) == Q(99, 100)
          and Q(1, 3*51*50) == Q(1, 7650) < Q(1, 5000), "1/7650")
    weights = [sum(Q(1, p*p) for p in primes(97) if p % 5 == k) for k in range(1, 5)]
    s = unit_coefficients(weights)
    check(1048, abs(s[0]-1j*s[1]-s[2]+1j*s[3]-4*weights[1]) < 1e-13
          and Q(2, 4) == Q(1, 2), "1/4 + 1/4 = 1/2")
    check(1049, max(abs(Q(50+e, 100+h)-Q(1, 2)) for e, h in product([-3, 3], [-4, 4]))
          == Q(5, 96), "5/96")
    rows8 = [[1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]
    check(1050, block(rows8[2], 1, step=2) == Q(64, 105)
          and all(block(row, start, s, 2) > 0 for row in rows8
                  for start in range(1, 401, 8) for s in (1, 2, 3)), "64/105")


def support_words(q, extra):
    return [(x, y, x, (extra*x+y) % q) for x, y in product(range(q), repeat=2)]


def support_rank(words, left):
    """Compute exact rational matrix rank before checking the subgroup formula."""
    right = sorted(set(range(4))-set(left))
    cells = {(tuple(word[j] for j in left), tuple(word[j] for j in right)) for word in words}
    rows, cols = (sorted({c[k] for c in cells}) for k in range(2))
    pivots = {}
    for u in rows:
        row = [Q(int((u, v) in cells)) for v in cols]
        for i in range(len(row)):
            a = row[i]
            if not a:
                continue
            if i not in pivots:
                pivots[i] = [x/a for x in row]
                break
            row = [x-a*y for x, y in zip(row, pivots[i], strict=True)]
    if len(pivots)*len(words) != len(rows)*len(cols):
        raise ValueError("Projection quotient differs from direct rank")
    return len(pivots)


def placed_words(check):
    systems = [support_words(q, k) for q in (2, 3) for k in (0, 1)]
    def profile(words):
        return [support_rank(words, [j for j in range(4) if m & (1 << j)])
                for m in range(16)]

    pair, mixed, ternary, ternary_sum = map(profile, systems)
    check(1051, (mixed[3], mixed[5], pair[3], pair[5]) == (4, 2, 4, 1),
          "rank is four")
    check(1052, (ternary_sum[5], ternary_sum[3]) == (3, 9), "3·9/9 = 3")
    check(1053, profile([(1-x, y, z, w) for x, y, z, w in systems[1]]) == mixed
          and Q(4, 3).denominator > 1, "quotient is 4/3")

    def costs(ranks, sites):
        return Counter(sum((b-a)*(ranks[sum(1 << j for j in order[:k])].bit_length()-1)
                           for k, (a, b) in enumerate(zip(sites, sites[1:]), 1))
                       for order in permutations(range(4)))

    check(1054, costs(mixed, [0, 1, 4, 6]) == {6: 8, 9: 16}
          and costs(pair, [0, 1, 4, 6]) == {3: 8, 9: 16}, "1·1 + 3·2 + 2·1 = 9")
    check(1055, costs(mixed, [0, 2, 2, 6]) == {6: 24}
          and costs(pair, [0, 2, 3, 6]) == {5: 8, 7: 16}, "mean 19/3")
    check(1056, 2*sqrt(6**2+8**2) == 20 and 2*sqrt(3**2+4**2) == 10,
          "2·10 = 20")
    check(1057, [m for m in range(16) if pair[m] != mixed[m]] == [5, 10]
          and 3*(3*Q(12, 25))+4*(4*Q(12, 25)) == 12, "25t = 12")
    check(1058, all(2*max(abs(u)-abs(v), 0) == abs(u+v)+abs(u-v)-2*abs(v)
          for u, v in product(range(-8, 9), repeat=2))
          and sqrt(5**2 + 12**2)-12 == 1, "24 and 25")
    check(1059, [x*(x-24) for x in (Q(249, 10), Q(251, 10))] == [Q(2241, 100), Q(2761, 100)]
          and 18*(18-16) == 36, "22.41")
    check(1060, [m for m in range(16) if ternary[m] != ternary_sum[m]] == [5, 10]
          and profile([((x+1) % 3, y, (z+2) % 3, u) for x, y, z, u in systems[3]]) == ternary_sum
          and 5+sqrt(5**2+12**2) == 18 and 81 % 8 != 0, "18 ln 3")


def word_counts(n, symbols):
    """Propagate word counts a letter at a time, without factorials."""
    distribution = Counter({(0,)*(symbols-1): 1})
    for _ in range(n):
        updated = distribution.copy()
        for place, amount in distribution.items():
            for j in range(symbols-1):
                nxt = list(place)
                nxt[j] += 1
                updated[tuple(nxt)] += amount
        distribution = updated
    return distribution


def cut_chains(check):
    rows = [(0, 4), (4, 0)]
    check(1061, min(map(sum, rows)) == 4 and sum(map(min, zip(*rows))) == 0 and
          [(3*x+y)/4 for x, y in zip(*rows)] == [1, 3], "means are 1 and 3")
    orders = [(0, 1, 1), (0, 0, 1)]
    bills = [prod(3/sum(Q(1, p**(v*s)) for v in row)
                  for p, row in zip([2, 3], orders)) for s in (1, 2)]
    check(1062, bills == [Q(27, 14), Q(54, 19)] and bills[0]**2 < 41, "54/19")

    def order2(x):
        return (x & -x).bit_length()-1

    check(1063, [order2(x*x+2*x+8) for x in (2, 6, 4, 12)] == [4, 3, 5, 4],
          "176 = 16·11")
    check(1064, all((u*u+2*u+4)*(u-2) == u**3-8 for u in range(-8, 9))
          and order2(-8) == 3, "U³ − 8")
    check(1065, list(word_counts(4, 2).values()) == [1, 4, 6, 4, 1]
          and sum(v for p, v in word_counts(3, 3).items() if sum(p) == 2) == 12, "3·2² = 12")
    scores = [Q(v, 2**k) for (k,), v in word_counts(5, 2).items()]
    check(1066, scores.count(max(scores)) == 2 and sum(scores)/max(scores) == Q(243, 80),
          "243/80")
    triangle = word_counts(4, 3)
    check(1067, len(triangle) == 15 and triangle[1, 1] == 12 and sum(triangle.values()) == 81
          and sum(v for (a, b), v in word_counts(5, 3).items() if a == 2) == 80, "10·2³ = 80")
    triangle = word_counts(8, 3)
    kept = {p: v for p, v in triangle.items() if min(p) >= 3}
    check(1068, len(kept) == 6 and sum(a <= 2 for a, b in triangle) == 24
          and Q(6, 5)**3 < 2 < Q(6, 5)**4, "1296/625")
    check(1069, sum(kept.values()) == 1302 and sum(triangle.values()) == 6561
          and sum(min(p) >= 3 for p in word_counts(10, 3)) == 15, "1,302 out of 6,561")
    four = word_counts(12, 4)
    check(1070, len(four) == 455 and sum(min(p) >= 3 for p in four) == 20 and
          four[3, 3, 3] == 369600 and word_counts(6, 4)[2, 2, 2] == 90 and
          Q(8, 7)**5 < 2 < Q(8, 7)**6, "369,600")


def local_predicates(check):
    check(1071, 30-prime_count(29, 1) == -10 and 18-prime_count(17, 11) == -2,
          "30 − 40 = −10")
    check(1072, all((-a)*(-a)-34 == a*a-34 for a in range(-20, 21))
          and 2**3-3*5*2 == -22, "8 − 30 = −22")
    check(1073, all(7-(7-a) == a for a in range(-30, 31)) and 3**2 == (-3)**2,
          "7 − (7 − a) = a")
    roots = [x*y for x in (2, 2) for y in (3, -3)]
    check(1074, roots == [6, -6, 6, -6] and sum(x*y for j, x in enumerate(roots)
          for y in roots[:j]) == -72, "−72")
    check(1075, Counter([1, 1, 2]) == Counter([2, 1, 1]) != Counter([1, 2, 2]) and
          all(Counter([x, -x, y, -y]) == Counter([-x, x, -y, y])
              for x, y in product(range(-5, 6), repeat=2)), "[2,1,1]")
    check(1076, all((t**p-t) % p == 0 for p in (3, 5) for t in range(p)) and
          (1-2*2)*(1-3*2) == 15, "t⁵ = t")
    triples = [(1, 6, 6), (2, 2, 9)]
    mids = [sum(x*y for j, x in enumerate(t) for y in t[:j]) for t in triples]
    check(1077, {(sum(t), prod(t)) for t in triples} == {(13, 36)}
          and mids == [48, 40] and 5*4*(mids[0]-mids[1]) == 160, "gap is 32")
    check(1078, [x*x+y*y for x, y in [(1, 4), (-1, -4), (1, 3), (-5, 2)]] ==
          [17, 17, 10, 29], "25 + 4 = 29")
    check(1079, [sum((y*y-x*x*x+x) % 5 == 0 for y in range(5)) for x in range(5)]
          == [1, 1, 2, 2, 1] and [y for y in range(17) if (y*y+120) % 17 == 0] == [4, 13],
          "1, 1, 2, 2, 1")
    check(1080, [(p+1-prime_count(p, d))*(len(cubic_roots(p))-1)
          for p in (13, 17) for d in (1, 11)] == [-6, 6, 0, 0]
          and len(cubic_roots(23)) == 2, "6·(−1) = −6")


def witness_census(n):
    counts = Counter()
    for cells in product([False, True], repeat=2*n):
        rows = list(zip(cells[::2], cells[1::2], strict=True))
        local = all(any(col) for col in zip(*rows))
        shared = any(all(row) for row in rows)
        counts[local, shared] += 1
    return counts


def witness_orders(accept):
    bits = (False, True)
    pairs = list(product(bits, repeat=2))
    fixed = any(all(accept(w, p, x) for p in bits) for w, x in pairs)
    staged = any(all(any(accept(w, p, x) for x in bits) for p in bits) for w in bits)
    local = all(any(accept(w, p, x) for w, x in pairs) for p in bits)
    return fixed, staged, local


def global_predicates(check):
    census = witness_census(2)
    check(1081, census[True, True] == 7 and not census[False, True], "4 + 4 − 1 = 7")
    check(1082, census[True, False] == 2 and witness_census(3)[True, False] == 12,
          "49 − 37 = 12")
    places = {5, 7, 13}
    check(1083, places-{7} == {5, 13} and places-{7, 13} == {5},
          "{7,13}")
    check(1084, (places-{2, 7}) | (places-{7, 11}) == places-{7}
          and {2, 7} & {7, 11} == {7}, "outside {7}")
    shapes = [x for x in product(range(1, 6), repeat=3) if sum(x) == 5]
    check(1085, len(shapes) == 6 and {tuple(sorted(x)) for x in shapes} ==
          {(1, 1, 3), (1, 2, 2)}, "[1,1,3] and [1,2,2]")
    check(1086, witness_orders(lambda w, p, x: w and p != x) == (False, True, True),
          "opposite of p")
    test = [(-2, -3), (2, -1), (3, 0), (2, 3)]
    check(1087, [(u <= 0 or k == 0 or k > 0 and u == 2 or (u, k) == (4, -1))
          for u, k in test] == [True, False, True, True], "order three at u = 2")
    check(1088, [(p, q) for p, q in product([False, True], repeat=2)
          if (p or q) and not (q and p)] == [(False, True), (True, False)], "p true and q false")
    check(1089, all(not ((not p or q) and p) or q for p, q in product([False, True], repeat=2)),
          "rule cert")
    check(1090, witness_orders(lambda w, p, x: w and p == x) == (False, True, True)
          and witness_orders(lambda w, p, x: w == p and x) == (False, False, True),
          "w = p and x = true")


def probe_facts(p):
    return p+1-prime_count(p), len(cubic_roots(p))-1, character([11], p), character([5], p)


def probe_values(p):
    b = len(cubic_roots(p))-1
    return [(p+1-prime_count(p, d))*b for d in (1, -11, 5, -55)]


def square_roots(p, value):
    return [x for x in range(p) if (x*x-value) % p == 0]


def defend_probes(check):
    labels = (1, -11, 5, -55)
    check(1091, [prime_count(13, d) for d in labels] == [8, 20, 20, 8]
          and [prime_count(29, d) for d in labels] == [40, 20, 40, 20]
          and 14**2-6**2 == 160 and 30**2-10**2 == 800, "30² − 10² = 800")
    check(1092, probe_facts(3)[:2] == (0, -1) and probe_facts(17)[:2] == (2, 0)
          and cubic_roots(17) == [5] and probe_values(41) == [-10, 10, -10, 10],
          "magnitude differs from 10")
    check(1093, probe_values(269) == [26]*4 and probe_facts(37) == (-2, 0, 1, -1)
          and probe_facts(257) == (2, -1, 1, -1), "K₂₅₇ = −2")
    values = {p: probe_values(p) for p in (3, 13, 17, 29, 41, 257, 269)}
    check(1094, all(len(set(zip(left, right))) == 4
          if left[0] and right[0] and len(set(left)) == len(set(right)) == 2
          and [x//left[0] for x in left] != [x//right[0] for x in right]
          else len(set(zip(left, right))) < 4 for left, right in product(values.values(), repeat=2))
          and list(zip(values[13], values[29])) == [(-6, 10), (6, -10), (6, 10), (-6, -10)],
          "at most two possible responses")
    coeffs = eta_product([4, 4, 8, 8], 317)
    cells = Counter(len(square_roots(101, x**3-121*x)) for x in range(101))
    check(1095, (coeffs[101], coeffs[173]) == (-2, -26)
          and cubic_roots(101) == [20, 89, 93] and cubic_roots(173) == [97, 110, 139]
          and cells == {1: 3, 2: 48, 0: 50} and prime_count(173, 5) == 148
          and modular_factor(101, 2, 2) == [1, -4, 206, -404, 10201]
          and modular_factor(173, 26, 2)[:3] == [1, -52, 1022], "206T² − 404T³ + 10201T⁴")
    def totals(counts):
        return tuple(sum(x*y for x, y in zip(counts, values[p])) for p in (29, 257, 13))
    check(1096, totals([3, 2, 4, 1]) == (40, 0, 12) and totals([3, 3, 1, 1]) == (0, -8, 0)
          and not any(totals(c) == (20, -8, 0) for c in product(range(9), repeat=4)
                      if sum(c) == 8), "3.5 copies")
    fib = [(square_roots(p, -11), square_roots(p, 5)) for p in (13, 29, 257, 269)]
    check(1097, fib == [([], []), ([], [11, 18]), ([62, 195], []), ([127, 142], [126, 143])]
          and square_roots(37, -11) == [10, 27] and not square_roots(37, 5),
          "zero and four")
    primes = [p for p in range(3, 318, 2) if p not in (5, 11, 23)
              and all(p % j for j in range(2, int(sqrt(p))+1))]
    check(1098, all((a != 0) == (p % 4 == 1) and (b != 0) == (character([23], p) == 1)
          and coeffs[p] == a and s*t*a*b == probe_values(p)[3]
          for p in primes for a, b, s, t in [probe_facts(p)]), "The residues are 14 and 4")
    units = [m for m in range(5060) if gcd(m, 5060) == 1]
    by_type = Counter((character([11], m), character([5], m)) for m in units
                      if m % 4 == 1 and character([23], m) == 1)
    early = [p for p in primes if p < 257 and p % 4 == 1 and probe_facts(p)[2:] == (1, -1)]
    check(1099, len(units) == 1760 and by_type == dict.fromkeys(product([-1, 1], repeat=2), 110)
          and early == [37, 53, 97, 113, 137, 157] and all(not probe_facts(p)[1] for p in early),
          "110/1760 = 1/16")
    exam = [probe_values(p) for p in (73, 101, 257, 173, 193, 277, 317)]
    check(1100, exam == [[6, -6, -6, 6], [-4, 4, -4, 4], [-2, -2, 2, 2],
                         [-52, 52, 52, -52], [14, -14, -14, 14], [18, -18, -18, 18],
                         [44, 44, -44, -44]] and prime_count(257, -55) == 260
          and cubic_roots(317) == [39, 132, 146], "three singleton and 128 double columns")


def check_exam():
    """Replay the cases in the separate Volume XI student paper and teacher key."""
    from check_research import expect, extension_count

    expect([prime_count(53, d) for d in (1, 5)], [40, 68], "A1")
    expect(extension_count(53, 2), 2720, "A1 quadratic archive")
    expect([53**3+1-(a**3-3*53*a) for a in (14, -14)], [148360, 149396], "A1 cubic")
    expect((cubic_roots(53), probe_values(53)), ([37], [0]*4), "A2 swap")
    expect([modular_factor(53, a, 0) for a in (14, -14)], [[1, 0, -90, 0, 2809]]*2, "A2")
    expect([pow(4, i, 11) for i in range(1, 6)], [4, 5, 9, 3, 1], "A3 return")
    expect(grid(11, 7), [0, -1, -1, 1, -1, -1, 0, -1, -1, 1], "B1 grid")
    expect((legendre_count(11, 7), legendre_count(11, 8)), (16, 8), "B1 census")
    rows = [(1, s, t, s*t) for t in (1, -1) for s in (1, -1)]
    expect([sum(k*x for k, x in zip((4, 4, 1, 3), col)) for col in zip(*rows)],
           [12, -2, 4, 2], "B2 inversion")
    expect([sum((1j**j)**i * w for i, w in enumerate([1, 1j, -1, -1j]))
            for j in range(4)], [0, 0, 0, 4], "B3 projection in power order")
    expect([support_rank(support_words(2, i), [0, 2]) for i in [0, 1]], [1, 2], "C1")
    expect((8*2, 8+sqrt(8**2+15**2), 2*sqrt(8**2+15**2)), (16, 25, 34), "C1 prices")
    kept = {k: v for k, v in word_counts(6, 3).items() if min(k) >= 2}
    expect((6**4 > 2*5**4, len(kept), kept[2, 2], sum(kept.values())), (True, 6, 90, 260), "C2")
    expect(witness_orders(lambda w, p, x: w == p), (False, False, True), "C3")
    expect([probe_facts(p) for p in (53, 233, 349, 409, 593)],
           [(14, 0, 1, -1), (26, -1, -1, -1), (-10, -1, -1, 1),
            (-6, -1, -1, 1), (-46, 2, -1, -1)], "D1")
    expect([probe_values(p)[1] for p in (233, 349, 593)], [26, -10, 92], "D2")
    expect((prime_count(593, -11), cubic_roots(593), modular_factor(593, 46, 2)),
           (548, [47, 65, 481], [1, -92, 3302, -54556, 351649]), "D2 forecast")
    separating = [x for x in range(1, 5060, 4) if gcd(x, 5060) == 1
                  and character([23], x) == 1 and character([11], x) == -1]
    expect(len(separating), 220, "D3 classes")


def synthesis_examples(check):
    check_exam()
    seminar(check)
    marked_lines(check)
    product_fibers(check)
    unit_filters(check)
    progressions(check)
    placed_words(check)
    cut_chains(check)
    local_predicates(check)
    global_predicates(check)
    defend_probes(check)
