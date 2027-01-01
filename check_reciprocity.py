"""Worked examples and counterexamples for Volume XIII. All checks run offline."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import gcd, isqrt, prod


def precision_and_lifts(check):
    def depth(p, x):
        if not x:
            raise ValueError("Use the zero case separately")
        n = 0
        while x % p == 0:
            n, x = n+1, x//p
        return n

    def roots(q, c):
        return [x for x in range(q) if (x*x-c) % q == 0]

    check(1201, [depth(p, x*x+1) for p in (5, 29) for x in (2, 12)] == [1, 1, 0, 1]
          and Q(145, 29**2) == Q(5, 29), "5/29, with depth −1")
    check(1202, [x for x in range(25) if x % 5 == 3] == [3, 8, 13, 18, 23]
          and -7 % 25 == 18 and depth(5, 43+7) == 2, "−7 = 18 − 25")
    check(1203, [depth(5, x) for x in (50, 75, 125)] == [2, 2, 3] and
          all(depth(3, a+b) >= min(depth(3, a), depth(3, b))
              for a, b in product(range(-18, 19), repeat=2) if a*b*(a+b)), "50 + 75 = 125")
    sums = [sum(2*3**j for j in range(k)) for k in range(1, 12)]
    check(1204, sums[:4] == [2, 8, 26, 80] and all(depth(3, x+1) == k
          for k, x in enumerate(sums, 1)), "26 modulo 27")
    check(1205, [depth(7, a)-depth(7, b) for a, b in [(14, 3), (6, 5), (9, 7)]] == [1, 0, -1]
          and (2*6-5) % 7 == 0 and (19*4-1) % 25 == 0, "5/6 with residue 5 · 6")
    check(1206, [b for b in (13, -7) if b % 5 == -2 % 5 and b % 25 == 68 % 25] == [-7]
          and -57 % 125 == 68, "−7, whose remainder is 18")
    check(1207, [roots(q, -1) for q in (5, 25, 125)] == [[2, 3], [7, 18], [57, 68]], "57 + 68 = 125")
    check(1208, roots(625, -1) == [182, 443] and Q(18)-Q(325, 36) == Q(323, 36)
          and 443*36-323 == 15625, "15625 = 25 · 625")
    check(1209, [(x % 125, (x*x+1) % 625) for x in [182, 443, 57]]
          == [(57, 0), (68, 0), (57, 125)], "0, 0 and 125")
    check(1210, all(roots(3, c) == [0] and roots(9, c) == [0, 3, 6] for c in (9, 18, 36))
          and roots(27, 9) == roots(27, 36) == [3, 6, 12, 15, 21, 24] and not roots(27, 18),
          "3, 6, 12, 15, 21 and 24")


def local_extensions(check):
    def mul(x, y, d, p):
        a, b = x
        c, h = y
        return (a*c + d*b*h) % p, (a*h + b*c) % p

    def units(d, p):
        pairs = list(product(range(p), repeat=2))
        return [x for x in pairs if any(mul(x, y, d, p) == (1, 0) for y in pairs)]

    check(1211, len(units(-1, 7)) == 48 and mul((2, 1), (6, 4), -1, 7) == (1, 0)
          and mul((1, 1), (2, 1), -1, 3) == (1, 0), "6 + 4i")
    check(1212, len(units(2, 5)) == 24 and mul((0, 1), (0, 1), 5, 5) == (0, 0),
          "Both quotients by 5 have 25 elements")
    check(1213, not any((a+b-5) % 25 == (a*b-10) % 25 == 0
                        for a, b in product(range(25), repeat=2)), "divisible by 25, whereas 10")
    check(1214, [3*j+k for k, j in enumerate([2, 1, 0])] == [6, 4, 2]
          and min(Q(6, 3), Q(4, 3), Q(2, 3)) == Q(2, 3), "base scale gives 2/3")
    check(1215, 9**3 == 729 == 3**6 and 125**8 == (5*5)**12, "125⁸ = 5²⁴")
    check(1216, {a+3*b for a, b in product(range(3), repeat=2)} == set(range(9))
          and [mul((1, 1), (1, 1), d, 3) for d in (-1, 3)] == [(0, 2), (1, 2)], "card 7")
    check(1217, (1-3*4)*(4-3) == (1*2+3*2)**2-3*(1+4)**2 == -11, "64 − 75 = −11")
    check(1218, all((a*a-d*b*b) % 3 == (a*a+b*b if d == -1 else a*a) % 3
                    for d in (-1, 3) for a, b in units(d, 3))
          and [4-d for d in (-1, 3)] == [5, 1], "The norms are 5 and 1")

    def routes(r):
        return (r*r-4)**2+(2*r)**2, (r*r+4)**2-3*(2*r)**2

    check(1219, routes(1) == (13, 13) and routes(3) == (61, 61)
          and all(x == y for x, y in map(routes, range(-9, 10))), "169 − 108 = 61")
    check(1220, [len(units(d, 5)) for d in [2, 5, 10]] == [24, 20, 20]
          and all(x*x % 5 != 2 for x in range(5)), "4 · 5 = 20 units")


def prime_lattices(check):
    def product_pair(c, v, w):
        a, b = v
        r, s = w
        return a*r+c*b*s, a*s+b*r+b*s

    def roots(d, p):
        return [x for x in range(p) if (x*x-x+(1-d)//4) % p == 0]

    def det(g):
        return g[0][0]*g[1][1]-g[0][1]*g[1][0]

    def gram(c, basis):
        def tr(z):
            return 2*z[0]+z[1]
        return [[tr(product_pair(c, v, w)) for v in basis] for w in basis]

    check(1221, 1+4*3 == 13 and det([(1, 0), (-1, 2)]) == 2
          and product_pair(3, (0, 1), (0, 1)) == (3, 1), "η² − η = 3")
    check(1222, [(m, b) for m, b in product(range(2), repeat=2)
          if (m*m-6*b*b) % 4 == 0] == [(0, 0)] and Q(1-6, 4) == Q(-5, 4), "norm −5/4")
    check(1223, product_pair(3, (2, 1), (1, -2)) == (-4, -5)
          and product_pair(1, (1, 2), (3, -1)) == (1, 3), "−4 − 5η")
    check(1224, [roots(5, p) for p in (11, 3, 5)] == [[4, 8], [], [3]]
          and (2*3-1) % 5 == 0, "5O = (5, ω − 3)²")
    check(1225, roots(17, 2) == [0, 1] and roots(5, 2) == [] and
          {(a-b) % 2 for a, b in product(range(2), repeat=2)} == {0, 1}, "2 splits into (2, η)")
    last = product_pair(1, (-3, 1), (-3, 1))
    check(1226, last == (10, -5) and product_pair(1, last, (1, 1)) == (5, 0)
          and product_pair(1, (-4, 1), (-8, 1)) == (33, -11), "10 − 5ω")
    check(1227, 2*Q(1, 2) == 4*Q(1, 4) == 1 and min(-2, 1-4) == -3, "θ⁻³ = θ/4")
    data = [(2, 2, 1), (1, 1, 0)]
    check(1228, sum(e*f for e, f, d in data) == 5 and prod(5**(f*d) for e, f, d in data) == 25,
          "5² = 25")
    check(1229, [det(gram(3, [(1, 0), w])) for w in [(0, 1), (-1, 3)]] == [13, 117],
          "9 · 13 = 117")
    check(1230, [roots(21, p) for p in (2, 3, 5, 7)] == [[], [2], [0, 1], [4]]
          and [det(gram(5, [(1, 0), w])) for w in [(-1, 2), (0, 1)]] == [84, 21],
          "84 and 21 with index two")


def inertia_filtration(check):
    signs = list(product((1, -1), repeat=2))
    check(1231, [s for s in signs if prod(s) == 1] == [(1, 1), (-1, -1)]
          and [s for s in signs if 2*s[0] % 5 == 2] == [(1, 1), (1, -1)],
          "stabilizer is {1, t}")
    outside = [(a, b) for a, b in product(range(2), range(3)) if a]
    check(1232, [x for x in range(7) if x**3 % 7 == 1] == [1, 2, 4]
          and len(outside) == 3 and any((2*b)%3 != 0 for _, b in outside),
          "simple-root lifting at 1, 2 and 4")
    g, h = (1, 0, 2), (0, 2, 1)
    check(1233, h[0] == 0 and g[h[g[0]]] == 2 and all(
          perm[perm.index(x)] == x for perm in permutations(range(3)) for x in range(3)),
          "0 → 1 → 2 → 2")
    check(1234, gcd(50, 5**5) == 25 and 50//25 == 2 and pow(-1, 5, 5) != 1,
          "kernel has order 25")

    def valuation(p, n):
        depth = 0
        while n % p == 0:
            n //= p
            depth += 1
        return depth

    # In these Eisenstein quadratic bases the discriminant depth is break + 1.
    check(1235, [valuation(p, 4*d)-1 for p, d in ((3, 3), (2, 6))] == [0, 2], "−2√6 has depth three")

    # For an odd exponent a ≠ 1, ζ^(a-1) has order 8/gcd(8,a-1).
    # Its gap from 1 has upstairs depth gcd(8,a-1).
    gap = {a: gcd(a-1, 8) for a in (3, 5, 7)}
    groups = [{1} | {a for a, r in gap.items() if r >= j+1} for j in range(5)]
    check(1236, groups[2] == groups[3] == {1, 5} and 3**2 % 8 == 1 and all(
          (a*b)%8 in row for row in groups for a, b in product(row, repeat=2)),
          "true pair is {1, 5}")

    def times(sizes):
        return [Q(sum(sizes[1:k+1]), sizes[0]) for k in range(1, len(sizes))]

    check(1237, times(list(map(len, groups))) == [1, Q(3, 2), 2, Q(9, 4)]
          and times([6, 3, 3, 1]) == [Q(1, 2), 1, Q(7, 6)], "1/2, 1 and 7/6")
    check(1238, sum(gap.values()) == sum(len(g)-1 for g in groups) == 8
          and 2*sum(k-1 for k in [6, 3, 3, 1]) == 18, "2 · 9 = 18")
    check(1239, sum(k-1 for k in [5]*5+[1]*9) == 20 and all(
          sum([m-1]*n) == n*(m-1) for m in range(1, 11) for n in range(10)),
          "stretch 5 5")
    # The two power bases have discriminants 12 and 24.
    gaps = [valuation(2, 4*d) for d in (3, 6)]
    counts = [[1+int(j < r) for j in range(4)] for r in gaps]
    check(1240, gaps == [2, 3] and counts == [[2, 2, 1, 1], [2, 2, 2, 1]],
          "C moves first")


def conductors_and_factors(check):
    def s(v):
        x, y, z = v
        return y, x, -z

    def t(v):
        x, y, z = v
        return -x, -y, z

    grid = list(product(range(-3, 4), repeat=3))
    check(1241, [v for v in grid if s(v) == t(v) == v] == [(0, 0, 0)]
          and all((s(v) == v) == (v[0] == v[1] and v[2] == 0) for v in grid),
          "intersection is zero")
    check(1242, (5+2+2)//3 == 3 and gcd(3, 7**3) == 1, "projection has trace (5 + 2 + 2)/3 = 3")
    check(1243, [[y for y in range(m) if (2*y) % m == 0] for m in (5, 2, 9, 6)]
          == [[0], [0, 1], [0], [0, 3]], "−3 ≡ 3")

    def sign(a, name):
        return prod((1 if a % 4 == 1 else -1) if letter == "A"
                    else (1 if a in (1, 7) else -1) for letter in name)

    full, half = (1, 3, 5, 7), (1, 5)
    groups = (full, full, half, half, (1,))

    def fixed(name, row):
        return all(sign(a, name) == 1 for a in row)

    def report(lines):
        sizes = [sum(fixed(name, row) for name, _ in lines) for row in groups]
        exponent = sum(Q(len(row)*(len(lines)-k), len(full))
                       for row, k in zip(groups, sizes))
        coeff = [1]
        for name, eigenvalue in lines:
            if fixed(name, full):
                coeff = [x-eigenvalue*y for x, y in zip(coeff+[0], [0]+coeff)]
        return sizes, exponent, coeff

    check(1244, [sign(a, "AB") for a in full] == [1, 1, -1, -1]
          and report([("AB", 1)])[1] == 3, "Swan term is 2 and the exponent is 3")
    lines = [("A", 1), ("A", -1), ("B", 1), ("", 1)]
    check(1245, report(lines)[:2] == ([1, 1, 3, 3, 4], 7), "Swan term is 4 and the exponent is 7")
    charges = [g*c for g, c in [(4, 3), (4, 3), (2, 1), (2, 1)]]
    check(1246, sum(charges) == 28 and divmod(sum(charges[:2]), 4) == (6, 0),
          "24 = 4 · 6")
    check(1247, all(1-x*x == (1-x)*(1+x) for x in range(-7, 8))
          and report([("", 1), ("", -1), ("A", 1)])[2] == [1, 0, -1], "1 − T² in both cases")
    check(1248, sum(a*b == 1 for a, b in product((1, -1, -1), (-1, -1))) == 4
          and not any(b == 1 for b in (-1, -1)), "6 − 4 = 2")
    check(1249, all((-x)*(-y) == x*y for x, y in product(range(-7, 8), repeat=2))
          and -(-4)*3 == 12, "starts at −12 and becomes 12")
    flipped = [(name+"A", e) for name, e in lines]
    sample = [("A", 1), ("B", -1), ("", -1)]
    check(1250, report(lines) == ([1, 1, 3, 3, 4], 7, [1, -1])
          and report(flipped) == ([2, 2, 3, 3, 4], 5, [1, 0, -1])
          and report(sample)[1:] == (5, [1, 1])
          and report([(name+"B", e) for name, e in sample])[1:] == (6, [1, 1]),
          "fixed dimensions are 2,2,3,3,4")


def norm_quotients(check):
    def depth(p, n):
        d = 0
        while n and n % p == 0:
            d += 1
            n //= p
        return d

    def qdepth(p, x):
        return depth(p, x.numerator)-depth(p, x.denominator)

    x = Q(175, 4)
    check(1251, qdepth(5, x) == 2 and [x/u**2 for u in [5, 15]] == [Q(7, 4), Q(7, 36)],
          "7/4 and 7/36")
    check(1252, [qdepth(5, v-1) for v in [6, 21, 6*21, Q(1, 21)]] == [1, 1, 3, 1],
          "126 and its gap is 125")
    check(1253, (11*21-1)//5 % 5 == 1 and (2*2-1) % 5 != 2 and all(
          ((1+p*a)*(1+p*b)-1)//p % p == (a+b) % p
          for p in (3, 5, 7) for a, b in product(range(p), repeat=2)), "231. The gap 230")
    counts = Counter((a*a-2*b*b)%5 for a, b in product(range(5), repeat=2) if a or b)
    check(1254, counts == {r: 6 for r in range(1, 5)} and (-2)%5 == 3, "six choices each")
    check(1255, (4**2*2-5)%27 == 0 and 7**2*2%9 == 8 and 98%27 == 17, "17 modulo 27")
    check(1256, [98*(19*19+b*b) for b in (0, 9)] == [35378, 43316]
          and {n%81 for n in (35378, 43316)} == {62}, "7938 = 98 · 81")
    check(1257, [2*r for r in (-2, 3)] == [-4, 6]
          and all(2*r != -3 for r in range(-8, 9)), "depth −3 is impossible")
    check(1258, [qdepth(5, v) for v in (125, Q(7, 25), Q(7, 125))] == [3, -2, -3]
          and Q(2, 3)**2 + Q(1, 3)**2 == Q(5, 9), "depths are 3, −2 and −3")
    check(1259, [qdepth(3, Q(11, n)) for n in [27, 81]] == [-3, -4]
          and (-3)%2 == 1, "−3 = 2(−2) + 1")

    def norm_pairs(p, d):
        return {(a*a-d*b*b) % (p*p) for a, b in product(range(p*p), repeat=2)}

    def classify(p, d, targets):
        ramified = norm_pairs(p, p)
        unramified = norm_pairs(p, d)
        return [(x%(p*p) in ramified, x%(p*p) in unramified) for x in targets]

    check(1260, classify(7, 3, [2, 3, 7, -7]) == classify(3, -1, [-2, 2, 3, -3])
          == [(True, True), (False, True), (False, False), (True, False)],
          "accepts 2 and −7")


def local_class_fields(check):
    check(1261, 3 not in {x*x%7 for x in range(1, 7)}
          and 0**2-7*1**2 == -7, "For 3 the maps give identity and conjugation")
    check(1262, [k%3 for k in (-1, 2, -2, 1, 4)] == [2, 2, 1, 1, 1]
          and Q(7, 5)/50 == Q(7, 250), "Their ratio 7/250")
    check(1263, all(n%2 == (n+4)%2 for n in range(4)) and 4%3 != 0,
          "Depths 0 and 4 name the same class")
    check(1264, [(3**(n%4), 3**((-n)%4)) for n in (2, -1)] == [(9, 9), (27, 3)],
          "27th and third powering")
    check(1265, -8+2*4 == 0 and len({n*4%12 for n in range(12)}) == 3,
          "exactly three images")
    check(1266, [j for j in range(8) if (-j)%8 == j] == [0, 4] and 8%5 != 2,
          "Only 0 and 4 are fixed")
    check(1267, (4%3, 3%6, (-3)%4, -2*4%12) == (1, 3, 1, 4),
          "Its norm has depth −8")
    log = {pow(2, j, 9): j for j in range(6)}
    check(1268, log[4] == 2 and {n for n in log if log[n]%3 == 0} == {1, 8}
          and {log[n]%2 for n in log if n%3 == 1} == {0}, "value at 4 is ζ²")
    check(1269, {n for n in log if log[n]%2 == 0} == {1, 4, 7} and log[(-2)%9]%2 == 0,
          "−2 reduces to 7")
    east, west = [1, 2, 4, 7], [7, 6, 4, 3]
    check(1270, [a+b for a, b in zip(east, west)] == [8, 8, 8, 10]
          and [-a%4 for a in east] == [3, 2, 0, 1], "3, 2, 0, 1")


def ray_classes(check):
    def residue(a, b, m):
        return a*pow(b, -1, m)%m

    # The three lattice generators of P² have gcd of maximal minors four.
    pairs = [(4, 0), (2, 2), (-4, 2)]
    index = gcd(*(x*w-y*z for (x, y), (z, w) in combinations(pairs, 2)))
    check(1271, index == 4 and all(x%2 == y%2 == 0 for x, y in pairs)
          and Q(3, 2)**2*2 == Q(9, 2) and 2 not in {x*x%5 for x in range(5)},
          "J² = (9/2) and J⁻¹ = P/3")
    check(1272, 80 < 9*9 and 9*Q(22, 7)**2 < 96 < 16*9
          and all([a for a in range(p) if (a*a+6)%p == 0] == [0] for p in (2, 3)),
          "only possible image of s is zero")
    check(1273, [isqrt(b//9) for b in (80, 81, 96)] == [2, 3, 3]
          and all(a*a+6*b*b != 2 for a, b in product(range(-2, 3), repeat=2)),
          "equalities by norms 6 and 4")
    check(1274, all((a*a+1)%3 for a in range(3)) and Q(1-5, 4) == -1,
          "Together η and −1 realize every sign")
    check(1275, [residue(a, b, 8) for a, b in ((7, 3), (5, 1), (3, 1), (11, 1))]
          == [5, 5, 3, 3] and (3+12)%5 == 0, "5, 5, 3 and 3")
    x, y = Q(11, 6), Q(16, 11)
    check(1276, x*y == Q(8, 3) and x/y == Q(121, 96) and (121-96)//5 == 5,
          "The denominator 96 is prime to 5")
    check(1277, [3**j%7 for j in range(6)] == [1, 3, 2, 6, 4, 5]
          and {a*a%8 for a in range(1, 8, 2)} == {1} and residue(3, 5, 8) == 7,
          "its orders are two and one")
    check(1278, [residue(a, b, 7) for a, b in ((15, 11), (3, 5), (3, 4))] == [2, 2, 6]
          and [residue(a, b, 5) for a, b in ((7, 3), (11, 2))] == [4, 3],
          "2, 2 and 6")
    positives = lambda m, p: [a for a in range(m) if gcd(a, m) == 1 and pow(a, (p-1)//2, p) == 1]
    check(1279, positives(28, 7) == [1, 9, 11, 15, 23, 25]
          and positives(20, 5) == [1, 9, 11, 19], "1, 15, 9, 23, 11 and 25")
    check(1280, [(p%7, p%4) for p in (11, 19, 53, 67)] == [(4, 3), (5, 3), (4, 1), (4, 3)]
          and [(p%5, p%8) for p in (17, 37, 41)] == [(2, 1), (2, 5), (1, 1)],
          "2, 2, 1 and at eight they are 1, 5, 1")


def idele_actions(check):
    def v(p, z):
        n = 0
        while z.numerator%p == 0:
            z /= p
            n += 1
        while z.denominator%p == 0:
            z *= p
            n -= 1
        return n

    check(1281, all([v(p, x) for x in (Q(p), Q(p+1), Q(2, p))] == [1, 0, -1]
          for p in (3, 5, 7, 11, 13, 17, 19)), "moving depth is −1")
    check(1282, [v(p, Q(3 if p == 3 else 1, 3)) for p in (2, 3, 5, 7)] == [0]*4,
          "1/3 at infinity, 1 at 3 and 1/3 at 5")
    inputs = [(2, 3), (5, -2), (2, -1)]
    check(1283, prod(Q(p)**n for p, n in inputs) == Q(4, 25)
          and prod(Q(p)**n for p, n in ((3, -2), (2, 1), (3, 2))) == 2,
          "only 2 is in its support")
    check(1284, Q(2, 5)*Q(2**2+1, 1+1) == 1 and Q(1, 9)*25*Q(9, (2**2+1)**2) == 1
          and not any((i*i+1)%3 == 0 for i in range(3)), "1/9 and 25")
    # For the discriminant −4, remove the power of 2 and use the odd residue.
    at2 = lambda n: 1 if n%4 == 1 else -1
    check(1285, [at2(x) for x in (3, -3)] == [-1, 1] and -1*at2(-3)*(-1) == 1,
          "term at 2 is identity")
    check(1286, {p for p in (2, 3, 5, 7, 11) if v(p, Q(-45, 14))} == {2, 3, 5, 7}
          and 17 not in {0, 7}.union({2, 7, 13}), "The label 17 is absent")

    def sign(n):
        assert n%7
        return 1 if n%7 in {i*i%7 for i in range(1, 7)} else -1

    def local(x):
        u = x/Q(7)**v(7, x)
        assert abs(u) == prod(Q(p)**v(p, x) for p in (2, 3, 5))
        return [sign(p)**(v(p, x)%2) for p in (2, 3, 5)] + [
            sign(u.numerator)*sign(u.denominator), 1 if x > 0 else -1]

    check(1287, local(Q(-14)) == [1, 1, 1, -1, -1] and sign(1) == 1,
          "The unit −2 gives −1")
    squares = {1, 2, 4}
    counts = Counter((a+b)%7 for a in squares for b in set(range(1, 7))-squares)
    check(1288, counts == {0: 3, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1}
          and [next(i for i in range(1, 7) if pow(p, i, 7) == 1) for p in (11, 13)] == [3, 2],
          "degrees three and one")
    check(1289, local(Q(-98, 9)) == [1, 1, 1, -1, -1]
          and local(Q(1, 3)) == [1, -1, 1, -1, 1]
          and local(Q(-45, 14)) == [1, 1, -1, 1, -1], "The unit is −45/2 with residue 2")
    triples = [local(Q(x)) for x in (3, -1, -3, 5, -5)]
    check(1290, all(prod(row) == 1 for row in triples)
          and [row[3] for row in triples[:4]] == [-1, -1, 1, -1]
          and [row[1]*row[4] for row in triples[:4]] == [-1, -1, 1, 1]
          and [triples[i][2]*triples[i][3] for i in (3, 1, 4, 0)] == [1, -1, -1, -1],
          "Omitting 5 and 7 gives the same three answers")


def tower_layers(check):
    def order(a, m):
        return next(i for i in range(1, m+1) if pow(a, i, m) == 1)

    check(1291, [j for j in range(27) if j%9 == 4] == [4, 13, 22]
          and 11*pow(2, -1, 27)%27 == 19 and order(19, 27) == 3, "19 modulo 27")
    check(1292, [order(4, 3**n) for n in range(1, 6)] == [1, 3, 9, 27, 81]
          and 3**2-1 == 8, "3² − 1 = 8")
    labels = [sum(3**j for j in range(n)) for n in range(5)]
    check(1293, labels == [0, 1, 4, 13, 40]
          and [pow(4, labels[n], 3**(n+1)) for n in range(1, 4)] == [4, 13, 40]
          and [31%n for n in (3, 9, 27)] == [1, 4, 4], "Adding 27 gives 40")
    coeff = [2, 5, 0, 7, -2, 0, 0, 0, 1]

    def fold(c, m):
        return [sum(c[k::3])%m for k in range(3)]

    check(1294, fold(coeff, 9) == [0, 3, 1] and fold(coeff, 3) == [0, 0, 1]
          and sum(coeff)%9 == 4, "starting sum 13")

    def by_t(c):
        return [(c[i-1]-c[i])%9 for i in range(3)]

    powers = [[1, 0, 0]]
    for _ in range(6):
        powers.append(by_t(powers[-1]))
    check(1295, powers[3] == [0, 3, 6] and powers[6] == [0]*3
          and [2-1+4, -1+2*4, 4] == [5, 7, 4], "5 + 7T + 4T²")
    p = 163
    w = pow(4, 27, p)
    roots = [pow(4, 3**n, p) for n in range(4)]
    rows = [[(1-t*w**j)%p for j in range(3)] for t in roots[:-1]]
    check(1296, all(p%d for d in range(2, isqrt(p)+1)) and roots == [4, 64, 40, 104]
          and rows == [[160, 74, 95], [100, 28, 38], [124, 79, 126]]
          and [prod(r)%p for r in rows] == [100, 124, 60]
          and [pow(t, -1, p) for t in roots[:3]] == [41, 135, 53]
          and (pow(4, -1, p), pow(41, 3, p), pow(-40, 3, p)) == (41, 135, 59),
          "59 modulo 163")
    check(1297, [3**n+2*n-4 for n in range(5)] == [-3, 1, 9, 29, 85]
          and 8+2*(5-3) == 12, "μ term contributes 18")
    check(1298, [3**n+3*n-3 for n in range(2, 6)] == [12, 33, 90, 255]
          and (91-2*33+12)%36 == 1, "36 does not divide 37")
    check(1299, all(((n+2 == n+2+max(0, n-k)) == (n <= k))
          and (n < k or n+2+2*max(0, n-k)+2*k == 3*n+2)
          for k in range(50) for n in range(k+5)), "slope is three")

    def chi(n, m):
        assert n%m
        return 1 if pow(n, (m-1)//2, m) == 1 else -1

    check(1300, (-3*pow(5, -1, 7))%7 == 5
          and chi(3, 7)*chi(5, 7)*chi(5, 7)*(-1) == 1
          and [chi(n, 3) for n in (2, 5, -10, 7)] == [-1, -1, -1, 1]
          and [order(7, m) for m in (3, 9)] == [1, 3],
          "one modulo three and three modulo nine")


def check_exam():
    """Check the new polynomial, filtration, local maps and global examples in the exam."""
    def expect(value, wanted, part):
        if value != wanted:
            raise ValueError(f"Reciprocity exam {part}: {value!r} != {wanted!r}")

    def roots(c, m):
        return [n for n in range(m) if (n*n-c)%m == 0]

    expect([roots(2, 7**n) for n in range(1, 4)], [[3, 4], [10, 39], [108, 235]], "A1")
    expect([(x%49, (x*x-2)%343) for x in (235, 108, 59)],
           [(39, 0), (10, 0), (10, 49)], "A2")
    expect(roots(147, 49), list(range(0, 49, 7)), "A3 first lifts")
    expect(roots(147, 343), [], "A3 obstruction")

    # Pairs encode powers of a and b or their character exponents, modulo two and four.
    group = set(product(range(2), range(4)))
    rows = [group, group] + [{(0, k) for k in range(4)}]*2 + [{(0, 0), (0, 2)}]*4
    lines = [(0, 0), (1, 0), (0, 2), (0, 1), (0, 3)]
    eigen = [-1, -1, 1, 1, 1]

    def fixed(h, twist):
        return [i for i, (u, v) in enumerate(lines)
                if all((2*u*a+(v+twist)*b)%4 == 0 for a, b in h)]

    expect(sum(len(h)-1 for h in rows), 24, "B1 different")
    for t, dims, num, eig in [(0, [1, 1, 2, 2, 3, 3, 3, 3], 104, [-1]),
                              (-1, [1, 1, 1, 1, 2, 2, 2, 2], 120, [1])]:
        expect([len(fixed(h, t)) for h in rows], dims, "B2 and B3 fixed spaces")
        expect(sum(len(h)*(5-len(fixed(h, t))) for h in rows), num, "B2 and B3 numerator")
        expect([eigen[i] for i in fixed(group, t)], eig, "B2 and B3 factor")

    expect([(j%4, (-j)%4) for j in (-1, 2, 4)], [(3, 1), (2, 2), (0, 0)], "C1")
    expect([j%2 for j in (-1, 2, 4)], [1, 0, 0], "C2")
    squares = {a*a%11 for a in range(1, 11)}
    expect(squares, {1, 3, 4, 5, 9}, "C3 units")
    norms = {(a*a-11*b*b)%121 for a, b in product(range(121), repeat=2)}
    expect([n%121 in norms for n in (2, 3, 11, -11)], [False, True, False, True], "C3 norms")
    expect([p%11 in squares for p in (2, 3, 5, 13)], [False, True, True, False], "D1")
    expect([len(roots(-11, p)) for p in (3, 5, 13)], [2, 2, 0], "D1 odd prime check")
    expect((-3*pow(5, -1, 11))%11, 6, "D2 unit")
    expect([1 if t in squares else -1 for t in (3, 5, 6, 10)], [1, 1, -1, -1], "D2 signs")
    expect([3**n+4*n-5 for n in (2, 3, 4, 5)], [12, 34, 92, 258], "D3 certified range")
    expect(5+88, 93, "D3 alternative continuation")
    print("Volume XIII exam, four papers and teacher calculations passed.")


UNIT_CHECKS = {
    121: precision_and_lifts,
    122: local_extensions,
    123: prime_lattices,
    124: inertia_filtration,
    125: conductors_and_factors,
    126: norm_quotients,
    127: local_class_fields,
    128: ray_classes,
    129: idele_actions,
    130: tower_layers,
}


def reciprocity_examples(check, lessons, selected=None):
    """Run the same worked examples for a single edit or the complete volume."""
    import json
    from check_lessons import ROOT, check_lesson

    reviews = json.loads((ROOT / "lesson-scores.json").read_text(encoding="utf-8-sig"))
    totals = []
    for unit in UNIT_CHECKS if selected is None else [selected]:
        first = 10*unit - 9
        numbers = list(range(first, first + 10))
        checked = []

        def record(n, witness, marker):
            if n not in numbers:
                raise ValueError(f"Lesson {n} is outside unit {unit}")
            check(n, witness, marker)
            checked.append(n)

        UNIT_CHECKS[unit](record)
        if sorted(checked) != numbers:
            raise ValueError(f"Missing or repeated example in unit {unit}")
        scores = []
        for n in numbers:
            name = lessons[n-1]
            problems, total = check_lesson(name, reviews[name])
            if problems:
                raise ValueError(f"{name}: {problems}")
            scores.append(total)
            text = (ROOT / name).read_text(encoding="utf-8-sig")
            lab = '<pre class="seminar-lean">' in text
            defense = '<h2>Check your work · 8 points</h2>' in text and '<strong>Scoring.</strong>' in text
            if lab != (n % 10 in {3, 6, 9}) or defense != (n % 10 == 0):
                raise ValueError(f"Review the activity and grading instructions for lesson {n}")
        totals.extend(scores)
        print(f"Unit {unit} · {first}–{first+9} · 6 mathematics, 3 Lean, 1 workshop "
              f"· mean {sum(scores)/len(scores):.2f}/32")
    if selected is None and sum(totals) < 29*len(totals):
        raise ValueError("Review the Volume XIII mean against the 29/32 target")
