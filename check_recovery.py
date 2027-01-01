"""Worked examples and counterexamples for Volume XII. All checks run offline."""

from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations, permutations, product
from math import prod


def shear_measurements(check):
    def step(v):
        return v[0] + v[1], v[1]

    def repeat(f, v, n):
        for _ in range(n):
            v = f(v)
        return v

    def trace(f, n):
        return repeat(f, (1, 0), n)[0] + repeat(f, (0, 1), n)[1]

    grid = list(product(range(-4, 5), repeat=2))
    check(1101, step((-2, 3)) == (1, 3) and all((step(v) == v) == (v[1] == 0) for v in grid),
          "the vectors with y = 0")
    check(1102, [repeat(step, (-4, 3), n)[0] for n in (3, 8, 11)] == [5, 20, 29], "(29, 3)")
    check(1103, step((2, -3)) == (-1, -3) and step((-5, 2)) == (-3, 2), "−5 + 2 = −3")
    check(1104, repeat(lambda v: (v[0]-2*v[1], v[1]), (3, -1), 4) == (11, -1), "(11, −1)")
    check(1105, all(trace(step, n) == 2 for n in range(51)) and
          repeat(lambda v: (2*v[0]+v[1], 2*v[1]), (0, 1), 2) == (4, 4), "1 − 8T + 16T²")
    check(1106, all(repeat(step, (x, y), n) == (x+n*y, y) for x, y in grid for n in range(11))
          and repeat(step, (0, 1), 0) != (1, 1), "recursive zero case returns (0, 1)")
    check(1107, all(((2*x-y, x) == (x, y)) == (x == y) for x, y in grid), "Both say x = y")
    check(1108, [trace(lambda v: (v[0], a*v[1]), 1) for a in (2, 3)] == [3, 4],
          "their traces are 3 and 4")
    check(1109, step((0, 1)) != (0, 1) and all((x, -y)[::-1] == (-y, x) for x, y in grid),
          "PF(x, y) = (−y, x) = GP(x, y)")
    def machine(v):
        x, y = v
        return 4*x-y, x+2*y

    check(1110, all(trace(machine, n) == 2*3**n and
                    trace(lambda v: (-v[1], v[0]-2*v[1]), n) == 2*(-1)**n for n in range(16))
          and all((machine((x, y)) == (3*x, 3*y)) == (x == y) for x, y in grid),
          "A reading of one identifies D within this pair")


def triangular_actions(check):
    grid = range(-5, 6)

    def move(n, v):
        return v[0]+n*v[1], v[1]

    def apply(a, b, d, v):
        return a*v[0]+b*v[1], d*v[1]

    def complement(a, b, d, t):
        return apply(a, b, d, (t, 1)) == (d*t, d)

    check(1111, move(-5, move(3, (1, 2))) == move(-2, (1, 2)) == (-3, 2),
          "ρ(−k) undoes ρ(k)")
    check(1112, [t for t in grid if complement(2, 1, 1, t)] == [-1] and
          not any(complement(1, 1, 1, t) for t in grid), "t + 1 = t")
    check(1113, all(move(a, move(b, v)) == move(a+b, v)
                    for a, b, v in product(grid, grid, product(grid, repeat=2))),
          "zero law fails at (1, 0)")
    check(1114, [move(1, (1, y))[0] for y in (0, 2)] == [1, 3], "both to 1 and to 3")
    check(1115, [sum(apply(2, 5, 3, v)) for v in ((1, 0), (0, 1))] == [2, 8],
          "2x + 8y")
    check(1116, all(move(a, (x, y))[1] == y for a, x, y in product(grid, repeat=3)) and
          Q(1, 2)*2 == 1 and 1 not in {2*y for y in grid}, "witness (0, t/2)")
    check(1117, complement(5, -6, 2, 2) and apply(5, -6, 2, (7, 3)) == (17, 6),
          "35 − 18 = 17")
    a = [(x, y, z) for x, y, z in product(grid, repeat=3) if (x+y, y+z, z) == (x, y, z)]
    b = [(x, y, z) for x, y, z in product(grid, repeat=3) if (x+y, y, z) == (x, y, z)]
    check(1118, len(a) == len(grid) and len(b) == len(grid)**2, "A basis is (1, 0, 0), (0, 0, 1)")
    check(1119, all(move(2, (x, 1)) != (x, 1) and (x+2) % 2 == x % 2 for x in grid),
          "x + 2 = x")
    check(1120, complement(3, 3, 1, Q(-3, 2)) and
          all(complement(2, r, 2+r, t) == (t == 1 or r == 0)
              and complement(2, 1, 2+r, t) == (r*t == 1) for t, r in product(grid, repeat=2)),
          "2-eigenspace now has dimension one instead of two")


def averaged_projections(check):
    def reflect(v):
        return v[0]+2*v[1], -v[1]

    def project(t, v):
        return v[0]+t*v[1], 0

    v = (0, 1)
    grid = list(product(range(-2, 3), repeat=2))
    check(1121, project(3, reflect(v)) == (-1, 0) and reflect(project(3, v)) == (3, 0),
          "R takes that vector to (−1, −1)")
    check(1122, all(project(t, v)[0]+project(t, reflect(v))[0] == 2*project(1, v)[0]
                    for t, v in product(range(-3, 4), grid)), "coefficient is −1")
    check(1123, len({(x+2) % 6 for x in range(6)}) == 6 and
          len({2*x % 6 for x in range(6)}) == 3, "Adding 2 is undone by adding 4")
    check(1124, all(3*project(1, v)[0]-2*project(2, v)[0] == project(-1, v)[0] for v in grid)
          and 2*2 != 2, "second application gives 4w")
    check(1125, reflect(project(Q(1, 2), v)) == (Q(1, 2), 0) and
          project(Q(1, 2), reflect(v)) == (Q(3, 2), 0), "Q′R gives (3/2, 0)")
    check(1126, sum([4, 4, -1]) == 7 and "abc".count("b") == 1 and "aac".count("b") == 0,
          "faulty total is 0")
    original = (4, 1, 7)
    mean = sum(original)//3
    check(1127, tuple(v-mean for v in original) == (0, -3, 3), "(4, 4, 4) + (0, −3, 3)")
    directions = set(permutations((1, -1, 0)))
    check(1128, len(directions) == 6 and (0, 1, -1) in directions
          and all(sum(d) == 0 for d in directions), "Two independent differences span U")
    check(1129, [6 % p for p in (2, 3, 5)] == [0, 0, 1], "Six reduces to 0, 0 and 1")
    check(1130, [(2*n) % 3 for n in range(4)] == [0, 2, 1, 0] and
          not any((x+2) % 3 == x for x in range(3)), "0 → 2 → 1 → 0")


def transported_maps(check):
    def turn(v):
        return -v[1], v[0]

    def adapter(a, c, v):
        return a*v[0]+c*v[1], c*v[0]-a*v[1]

    e, f = (1, 0), (0, 1)
    check(1131, all(adapter(a, c, turn(v)) == tuple(-x for x in turn(adapter(a, c, v)))
                    for a, c, v in product(range(-2, 3), [-2, 0, 1, 1j], [e, f]))
          and adapter(1, 1j, f) == (1j, -1), "The map is nonzero and has rank one")
    k, w = (-1j, 1), adapter(1, 1j, e)
    check(1132, adapter(1, 1j, k) == (0, 0) and turn(k) == tuple(-1j*x for x in k)
          and turn(w) == tuple(-1j*x for x in w), "J(−i, 1) = (−1, −i)")
    check(1133, {x for x in range(-10, 11) if (-x)**2 == 9} == {-3, 3} and
          {not x for x in [False]} != {False}, "The two points −3 and 3 are exchanged")
    shift = lambda v: (7*v[0]-7*v[0], 9*v[1]-7*v[1])
    check(1134, shift(e) == (0, 0) and shift(f) == (0, 2),
          "simplicity makes it all of V")
    check(1135, -1j/1j == -1 and -1j*1j == 1, "The transported T is multiplication by −1")
    i, j = (1, 0, 2), (0, 2, 1)
    check(1136, [j[i[x]] for x in range(3)] == [2, 0, 1] and i[j[0]] == 1,
          "j(i(0)) = j(1) = 2")
    B, C = [(2, 3), (1, 1)], [(0, 1), (-1, 4)]

    def mul(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

    def image(i, j):
        m = [[int((x, y) == (i, j)) for y in range(2)] for x in range(2)]
        return mul(mul(B, m), C)

    check(1137, image(0, 1) == [[-2, 8], [-1, 4]] and
          sum(image(i, j)[i][j] for i, j in product(range(2), repeat=2)) == 12,
          "Entry (1, 2) is 8")
    target = [1+2*(-1j)**n for n in range(4)]
    check(1138, [sum((t**n).conjugate()*z for n, z in enumerate(target))/4
                 for t in (1j, -1j)] == [0, 2], "Division by four gives zero and two")
    def pair(row):
        return sum(row[p]*v for p, v in zip([0, 1, 1, 1, 2, 2], [5, 1, 1, 1, -1, -1]))
    check(1139, list(map(pair, [(2, 0, -1), (1, -1, 1), (1, 1, 1)])) == [12, 0, 6],
          "5 − 3 − 2 = 0")
    S = lambda v: (-v[1], v[0]-v[1])
    check(1140, all(S(S(S(v))) == v and S(v) != v for v in (e, f))
          and all(turn((1, -z)) == (z, 1) for z in (1j, -1j)),
          "S²(x, y) = (y − x, −x)")


def triangle_reconstruction(check):
    perms = list(permutations(range(3)))
    e, s, r = (0, 1, 2), (0, 2, 1), (1, 2, 0)
    mul = lambda p, q: tuple(p[i] for i in q)
    inv = lambda p: tuple(p.index(i) for i in range(3))
    orbit = lambda p: {mul(mul(h, p), inv(h)) for h in perms}
    check(1141, sorted({len(orbit(p)) for p in perms}) == [1, 2, 3] and
          orbit(e) | orbit(s) | orbit(r) == set(perms), "class sizes 1, 3 and 2")
    fixed = lambda p: sum(i == v for i, v in enumerate(p))
    rows = [(1, 1, 1), (1, -1, 1), tuple(fixed(p)-1 for p in (e, s, r))]
    check(1142, rows[-1] == (2, 0, -1) and sum([8-5, 2-5, 5-5]) == 0,
          "Subtraction gives the plane row (2, 0, −1)")
    check(1143, mul(s, r)[0] == 2 and mul(r, s)[0] == 1 and
          all(mul(g, h)[x] == g[h[x]] for g, h, x in product(perms, perms, range(3))),
          "All 108 goals reduce to identical constructors")

    def count(v):
        return tuple(Q(sum(x*y*w for x, y, w in zip(v, row, (1, 3, 2))), 6) for row in rows)

    check(1144, [count(row) for row in rows] == [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
          "The squared norm is (4 + 3·0 + 2·1)/6 = 1")
    check(1145, count((7, -1, 1)) == (1, 2, 2) and count((4, 2, -2)) == (1, -1, 2),
          "These parts have dimension 1 + 2 + 2·2 = 7")
    check(1146, [count(v) for v in [(3, 1, 0), (3, -1, 0)]] == [(1, 0, 1), (0, 1, 1)]
          and sum([7, 3, 3, 2]) == 15, "Repeating the swap label makes both answers 15")
    regular = tuple(sum(mul(g, h) == h for h in perms) for g in (e, s, r))
    check(1147, count(regular) == (1, 1, 2) and sum(x[0]**2 for x in rows) == len(perms),
          "1 + 1 + 4 = 6")
    check(1148, regular == tuple(a+b+2*c for a, b, c in zip(*rows)) == (6, 0, 0)
          and tuple(a+b for a, b in zip(*rows[:2])) == (2, 0, 2),
          "For the two labs both rows are (6, 0, 0)")
    forwards = lambda x, y: (x+y, -x)
    backwards = lambda p, q: (-q, p+q)
    check(1149, forwards(2, 3) == (5, -2) and
          all(backwards(*forwards(x, y)) == (x, y) for x, y in product(range(-3, 4), repeat=2)),
          "(2, 3) goes to (5, −2)")

    def dims(v):
        return tuple(Q(sum(v[{3: 0, 1: 1, 0: 2}[fixed(p)]] for p in H), len(H))
                     for H in ([e, s], [e, r, mul(r, r)], perms))

    check(1150, dims((7, -1, 1)) == (3, 3, 1) and dims((8, 2, -1)) == (5, 2, 2)
          and count((8, 2, -1)) == (2, 0, 3), "The multiplicities are 2 trivial, 0 sign and 3 planes")


def cubic_moves(check):
    disc = lambda m: 4*m**3-27
    f = lambda m, x: x**3-m*x-1
    check(1151, [disc(m) for m in range(1, 5)] == [-23, 5, 81, 229]
          and [m for m in range(5) if not f(m, 1) or not f(m, -1)] == [0, 2],
          "The discriminant is 4·64 − 27 = 229")
    # Multiplication by the generator on the power basis 1, a, a².
    times_a = lambda x, y, z: (z, x+z, y)
    check(1152, times_a(-1, 0, 1) == (1, 0, 0) and times_a(0, 0, 1) == (1, 1, 0),
          "α = 1/(β − 1)")
    bits = list(product(range(2), repeat=2))
    check(1153, [(a, b) for a, b in bits if (a**3-a*b*b-b**3) % 2 == 0] == [(0, 0)]
          and [(a, b) for a, b in bits[1:] if (a**3-2*b**3) % 2 == 0] == [(0, 1)],
          "The pair (0, 1) of residues survives")
    delta = lambda a, b, c: (b-a)*(c-a)*(c-b)
    check(1154, delta(1, 3, 4) == -delta(3, 1, 4) == delta(4, 1, 3) == 6
          and delta(7, 13, 11) == -48, "Squaring gives 64δ²")
    group = list(permutations(range(3)))
    pos = [g for g in group if delta(*g) > 0]
    check(1155, [len([g for g in H if g[0] == 0]) for H in (group, pos)] == [2, 1] and
          all({g[0] for g in H} == {0, 1, 2} for H in (group, pos)), "The stabilizer is trivial")
    compose = lambda g, h: tuple(g[k] for k in h)
    sign = lambda g: (-1)**sum(g[i] > g[j] for i, j in combinations(range(3), 2))
    check(1156, len({g[:2] for g in group}) == 6 and
          all(sign(compose(g, h)) == sign(g)*sign(h) == delta(*compose(g, h))//2
              for g, h in product(group, repeat=2)), "Both signs on the left are −1")
    def on_pair(g, v):
        triple = (*v, -sum(v))
        return tuple(triple[g.index(i)] for i in range(2))
    r, s = (1, 2, 0), (0, 2, 1)
    check(1157, on_pair(r, (2, -3)) == (1, 2) and on_pair(s, (2, -3)) == (2, 1)
          and on_pair(compose(r, s), (2, -3)) == (-3, 2), "R(S(x, y)) = (y, x)")
    T = lambda x, y: (-x-2*y, 2*x+y)
    basis = [(1, 0), (0, 1)]
    check(1158, all(T(*on_pair(g, v)) == tuple(sign(g)*z for z in on_pair(g, T(*v)))
                    for g, v in product(group, basis)) and -1+2*2 == 3,
          "Its determinant is −1 + 4 = 3")
    def tr(g):
        return sum(on_pair(g, v)[i] for i, v in enumerate(basis))
    check(1159, all(tr(g) == tr(compose(s, compose(g, s))) == sum(g[i] == i for i in range(3))-1
                    for g in group) and on_pair(r, basis[0]) != on_pair(compose(r, r), basis[0]),
          "Testing that output distinguishes the chosen coordinates")
    check(1160, sum(tr(g)**2 for g in pos) == 2*len(pos)
          and delta(2, 1j, -1j)**2 == -100 and on_pair(s, (-2, 1)) == (-2, 1),
          "The vectors (−2, 1, 1) and (0, 1, −1)")


def prime_orbits(check):
    def roots(p, f):
        return [x for x in range(p) if f(x) % p == 0]

    def gaussian(p):
        return roots(p, lambda x: x*x+1)

    check(1161, [gaussian(p) for p in (3, 5, 13)] == [[], [2, 3], [5, 8]]
          and (-5-5) % 13 == 3, "−10 = 3 at P")
    check(1162, gaussian(2) == [1] and (-1) % 2 == 1 and (-1) % 3 != 1,
          "Inertia has size two")

    def square(z):
        # Binary coefficients of 1, w, w², reduced by w² = w + 1.
        z2 = (z & 1) + ((z >> 1) << 2)
        return z2 if z2 < 4 else z2 ^ 7

    check(1163, list(map(square, range(4))) == [0, 1, 3, 2] and
          all(square(square(z)) == z for z in range(4)), "The map exchanges w and 1 + w")

    f = lambda x: x**3-x-1
    check(1164, [roots(p, f) for p in (2, 5, 59, 7)] == [[], [2], [4, 13, 42], [5]]
          and not roots(7, lambda x: x*x+5*x+3), "The quotient modulo seven is X² + 5X + 3")
    perms = list(permutations(range(3)))
    e, r, s = (0, 1, 2), (1, 2, 0), (0, 2, 1)
    conjugate = lambda g, h: tuple(h[g[h.index(i)]] for i in e)
    check(1165, [len({conjugate(g, h) for h in perms}) for g in (r, e, s)] == [2, 1, 3]
          and conjugate(r, s) == (2, 0, 1), "there are six primes")
    fixed = lambda g, xs: sum(g[i] == i for i in xs)
    check(1166, all(fixed(g, e) == fixed(conjugate(g, h), e) for g, h in product(perms, repeat=2))
          and [fixed(g, [0, 0, 1]) for g in [(0, 0), (1, 1)]] == [2, 1],
          "The renamed list is [1, 1, 0]")
    powers = [pow(3, j, 7) for j in range(6)]
    check(1167, powers == [1, 3, 2, 6, 4, 5] and
          [(p % 7, pow(p, -1, 7)) for p in (2, 11, 13)] == [(2, 4), (4, 2), (6, 6)],
          "At 13 both exponents are 6")
    check(1168, all((1-t)*(1+t-t**3-t**4) == (1-t*t)*(1-t**3)
                    for t in range(-3, 4)), "1 + t − t³ − t⁴")

    def det_by_labels(g):
        signs = (-1)**sum(g[i] > g[j] for i, j in combinations(e, 2))
        return (1, 1-fixed(g, e), signs)

    check(1169, [det_by_labels(g) for g in (e, s, r)] == [(1, -2, 1), (1, 0, -1), (1, 1, 1)]
          and [sum((-1)**i*n for i, n in enumerate(det_by_labels(g))) for g in (e, s)] == [4, 0],
          "At −1 the identity gives 4 and the mirror gives 0")
    check(1170, all((f(x)-(x-3)*(x-10)**2) % 23 == 0 for x in range(23))
          and roots(2, lambda x: x*x-5) == [1] and not roots(2, lambda x: x*x-x-1),
          "The nonconstant line has eigenvalue −1 and denominator 1 + t")


def comparison_classes(check):
    pairs = {(j % 4, j % 6) for j in range(12)}
    check(1171, pairs == {(a, b) for a, b in product(range(4), range(6)) if (a-b) % 2 == 0}
          and len(pairs) == 12 and (0, 1) not in pairs, "There are twelve pairs")
    group = tuple(permutations(range(3)))
    digits = lambda g: sum(x == y for x, y in enumerate(g))
    plus = {g for g in group if digits(g) != 1}
    root = {g for g in group if digits(g) > 0}
    check(1172, (len(root), len(plus), len(root & plus)) == (4, 3, 1),
          "Their intersection is identity alone, of density 1/6")
    conjugate = lambda g, h: tuple(h[g[h.index(i)]] for i in range(3))
    check(1173, all(digits(g) == digits(conjugate(g, h)) for g, h in product(group, repeat=2))
          and conjugate((1, 2, 0), (0, 2, 1)) == (2, 0, 1), "Both r and srs⁻¹ = r²")

    def roots(p):
        return [n for n in range(p) if (n**3-n-1) % p == 0]

    check(1174, [roots(p) for p in (3, 7, 101)] == [[], [5], [20, 89, 93]],
          "Modulo 101 it has 20, 89 and 93")
    check(1175, [len(roots(p)) for p in (5, 7, 11, 17, 19, 59)] == [1, 1, 1, 1, 1, 3]
          and tuple(2+len(roots(p))-1 for p in (101, 7, 3)) == (4, 2, 1),
          "the row is (4, 2, 1)")
    ok = lambda p: p not in {2, 5, 23, 59}
    check(1176, [(ok(p), len(roots(p)) == 1) for p in (5, 3, 7)] ==
          [(False, True), (True, False), (True, True)], "The prime 7 is allowed and has the swap tag")
    # Check the algebraic step on all rows in a finite box, independently of prime existence.
    tags = [len(roots(p)) for p in (3, 7, 101)]
    def trace_row(row, tag):
        a, b, c = row
        return a+b*(-1 if tag == 1 else 1)+c*(tag-1)
    reports = {tuple(trace_row(row, tag) for tag in tags) for row in product(range(4), repeat=3)}
    check(1177, len(reports) == 4**3 and all(digits(g) == digits(tuple(g.index(i) for i in range(3)))
          for g in group), "The linear coefficient is minus the trace")
    check(1178, all(m*m < m*m+1 < (m+1)**2 and (m//2)**2 % 2 == 0
          and (m*m+1) % 7 not in {x*x % 7 for x in range(7)} for m in (60, 12))
          and 3601 % 3 == 3601 % 5 == 1 and 145 % 5 == 0, "3601 ≡ 3 modulo 7")
    check(1179, [digits(g) for g in group if (digits(g)-1) != 2*int(g in plus)] == [0, 0],
          "Both sample outputs reduce to [2, 0, 0, 0]")
    h = (1, 3, 5, 7)
    a, b = dict(zip(h, (1, -1, 1, -1))), dict(zip(h, (1, 1, -1, -1)))
    check(1180, all(v[x*y % 8] == v[x]*v[y] for x, y, v in product(h, h, (a, b)))
          and [x for x in h if 1+a[x] != b[x]*(1+a[x])] == [13 % 8]
          and {p % 8 for p in (17, 19, 7)} == set(h)-{5}, "their readings are 2 and −2")


def different_reductions(check):
    reflect = lambda p, x, y: ((x+y) % p, -y % p)
    check(1181, [reflect(3, 1, 0), reflect(3, -1, 2), reflect(3, 0, 1)] ==
          [(1, 0), (1, 1), (1, 2)], "We obtain a = b = 2")
    bits = list(product(range(2), repeat=2))
    check(1182, [(a, b) for a, b in bits if (a-b) % 2 == (2*b) % 2 == 0] == [(0, 0), (1, 1)]
          and len({(2*a % 4, 2*b % 4) for a, b in bits}) == 4, "It supplies a nonzero kernel vector")
    check(1183, all(reflect(2, *reflect(2, *v)) == v for v in bits) and
          [v for v in bits if reflect(2, *v) == v] == [(0, 0), (1, 0)],
          "The second proves both directions of the fixed-vector criterion")
    c = lambda x, y: (y, (x+y) % 2)
    check(1184, all(c(*c(*c(*v))) == v for v in bits) and
          all(c(*v) != v for v in bits if any(v)), "C³ = I")
    check(1185, all(p % p == (-p) % p and pow(2, p, p) != 0 and
                    all(n % p != (-n) % p for n in range(1, p)) for p in (3, 5)),
          "Their values at 1 are 0 and 2")
    check(1186, [r for r in range(18, 26) if r % 7 == 4] == [18, 25] and
          [r for r in range(9) if r % 3 == 2] == [2, 5, 8], "Both 18 = 4 + 2·7 and 25 = 4 + 3·7 fit")
    check(1187, all(reflect(2, x, y)[1] == y for x, y in bits) and
          sum(((x+y) % 2, y, z) == (x, y, z) for x, y, z in product(range(2), repeat=3)) == 4,
          "The fixed plane is y = 0")
    check(1188, sum((y, z, z) == (0, 0, 0) for x, y, z in product(range(5), repeat=3)) == 5 and
          sum(z == 0 for x, y, z in product(range(5), repeat=3)) == 25,
          "For the diagonal matrix only z has to vanish")

    def determinant(m):
        return sum((-1)**sum(p[i] > p[j] for i, j in combinations(range(3), 2))
                   * prod(m[i][p[i]] for i in range(3)) for p in permutations(range(3)))

    check(1189, all(determinant(((3, b, c), (0, 4, -2), (0, -3, 1))) == -6
                    for b, c in product(range(-2, 3), repeat=2))
          and determinant(((0, -1, 0), (-1, 1, 0), (0, 0, -2))) == 2, "The second minor is 2")
    triples = list(product(range(3), repeat=3))
    check(1190, abs(determinant(((1, 1, 1), (1, 0, -1), (0, 1, -1)))) == 3 and
          sum(x == y == z for x, y, z in triples) == 3 and
          sum((t, (-a-b) % 3, a) == (t, a, b) for t, a, b in triples) == 9,
          "The total fixed dimension is two")


def recovery_defense(check):
    vals = list(product(range(-2, 3), repeat=3))
    check(1191, sum((x+y, y, -z) == (x, y, z) for x, y, z in vals) == 5 and
          sum((x, y, -z) == (x, y, z) for x, y, z in vals) == 25 and
          all(1+1+(-1)**k == 2+(-1)**k for k in range(-4, 5)),
          "The fixed dimension increases from one to two")
    C = {(x, y, z) for x, y, z in vals if y == z == 0}
    A = {v for v in vals if v[2] == 0}
    B = {v for v in vals if v[1] == 0}
    check(1192, A & B == C and {tuple(a+b for a, b in zip(x, y)) for x, y in product(A, B)} >= set(vals)
          and Counter([1, 1, -1]) == Counter([1, -1, 1]), "The common lower part C contributes one trivial line")
    t = ((1, 3, -1), (0, 2, 4), (0, 0, 3))
    check(1193, [sum(t[i][i] for i in xs) for xs in ([0, 1, 2], [0, 1, 1, 2])] == [6, 8],
          "The full tagged list gives 1 + 2 + 2 + 3 = 8")
    check(1194, [(i, j) for i, j in product(range(6), repeat=2) if i+j == 5 and 2*i-j == 4]
          == [(3, 2)] and all(Q(2)**n+Q(2)**n == Q(2)**(n+1) for n in range(-6, 7)),
          "a = (4 + 5)/3 = 3 and b = 2")
    check(1195, (3 % 3, -3 % 3, 2*2 % 3) == (0, 0, 1) and 1 % 3 != (-1) % 3,
          "Averaging is valid because 2 has an inverse modulo three")
    check(1196, sum(w*u*v for w, u, v in zip((1, 3, 2), (2, 0, -1), (5, 1, -1))) == 6*2 and
          all(6*k % 3 == 0 for k in range(10)), "1·2·5 + 3·0·1 + 2·(−1)·(−1) = 12")
    rows = [(1, -1), (1, -1), (-1, 1)]
    check(1197, all(sum(v) == 0 for v in rows) and
          [sum(a*b for a, b in zip(rows[0], q)) for q in rows[1:]] == [2, -2],
          "Their traces are 2 and −2")
    trans = lambda a, x, y: (x+a*y, y)
    check(1198, trans(4, 0, 1) == (4, 1) and
          all(trans(3*k, 3*x, y) == (3*trans(k, x, y)[0], y) for x, y, k in vals),
          "At (1, 2) the first action is the identity")
    check(1199, all(trans(-3*n, x, y) == reduce(lambda v, _: trans(-3, *v), range(n), (x, y))
                    for n, (x, y) in product(range(8), product(range(3), repeat=2))) and
          trans(-3, 0, 1) != (0, 1), "The point (0, 1) goes to (−3, 1)")
    m = 4*101*7*3
    d = m*m+1
    counts = [(i, j, k) for i, j, k in product(range(9), repeat=3)
              if (i+j+2*k, i-j, i+j-k) == (8, 0, 2)]
    samples = [[x for x in range(p) if (x**3-x-1) % p == 0] for p in (101, 7, 3)]
    check(1200, samples == [[20, 89, 93], [5], []] and counts == [(2, 2, 2)] and m*m < d < (m+1)**2 and
          all(d % p == 1 for p in (3, 7, 101)) and
          sum((x+y) % 5 == x for x, y in product(range(5), repeat=2)) == 5,
          "The row (8, 0, 2) gives")


def check_exam():
    """Recalculate the changed inputs of the four-sheet examination."""
    def expect(value, wanted, part):
        if value != wanted:
            raise ValueError(f"Recovery exam {part}: {value!r} != {wanted!r}")

    for n in range(1, 10):
        for x, y in product(range(-2, 3), repeat=2):
            result = reduce(lambda v, _: (2*v[0]-3*v[1], 2*v[1]), range(n), (x, y))
            expect(result, (2**n*x-3*n*2**(n-1)*y, 2**n*y), "A1")
    expect(2*2**4, 32, "A1 trace")
    expect([v for v in range(-4, 5) if 2*5-3*v == 2*5], [0], "A2 and A3")

    def parts(d, s, r):
        return [Q(d+3*s+2*r, 6), Q(d-3*s+2*r, 6), Q(2*d-2*r, 6)]
    expect(parts(9, -1, 0), [1, 2, 3], "B1")
    fixed = (Q(9-1, 2), Q(9+0+0, 3), Q(9-3+0, 6))
    expect(fixed, (4, 3, 1), "B2")
    expect(fixed[0]+fixed[1]-fixed[2], 6, "B2 span")
    expect(parts(9, -1, 3), [2, 3, 2], "B3")
    f = lambda x: x**3-4*x-1
    expect((f(1), f(-1), 4*4**3-27), (-4, 2, 229), "C1")
    roots = [[x for x in range(p) if f(x) % p == 0] for p in (3, 7, 37)]
    expect(roots, [[], [3], [21, 24, 29]], "C2 roots")
    for lengths, coefficients in [([3], (1, 1, 1)), ([1, 2], (1, 0, -1)), ([1, 1, 1], (1, -2, 1))]:
        for t in range(-2, 3):
            expect(prod(1-t**k for k in lengths), (1-t)*sum(a*t**i for i, a in enumerate(coefficients)),
                   "C2 orbit determinant")
    expect({len(row) for row in roots}, {0, 1, 3}, "C3 cover")
    expect([(x, y) for x, y in product(range(2), repeat=2) if (x+3*y) % 2 == x],
           [(0, 0), (1, 0)], "D1")
    for p, size in [(2, 2), (5, 25)]:
        expect(len({((x-3*y) % p, 2*y % p) for x, y in product(range(p), repeat=2)}), size, "D2")
    expect((8 % 7, (1-7) % 7), (1, 1), "D3")
    expect(len({((a+b) % 7, (a-b) % 7) for a in range(7) for b in range(7-a)}), 28, "D3 repair")
    print("Recovery exam inputs, four sets of calculations and the bounded-dimension repair passed.")


UNIT_CHECKS = {
    111: shear_measurements,
    112: triangular_actions,
    113: averaged_projections,
    114: transported_maps,
    115: triangle_reconstruction,
    116: cubic_moves,
    117: prime_orbits,
    118: comparison_classes,
    119: different_reductions,
    120: recovery_defense,
}


def recovery_examples(check, lessons, selected=None):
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
        raise ValueError("Review the Volume XII mean against the 29/32 target")
