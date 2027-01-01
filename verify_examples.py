"""Reproduce numerical examples from the complete course with the standard library.

Each check names a lesson, computes a witness independently and looks for a
corresponding result on the page. These are examples, not proofs of the cited
theorems or certification of the preprints.
"""

import cmath
import math
from collections import Counter
from fractions import Fraction as Q
from html.parser import HTMLParser
from itertools import permutations, product

from check_lessons import Curriculum, LESSONS, ROOT
from check_synthesis import synthesis_examples
from check_recovery import UNIT_CHECKS, recovery_examples, check_exam as check_recovery_exam
from check_reciprocity import (UNIT_CHECKS as RECIPROCITY_UNITS, reciprocity_examples,
                               check_exam as check_reciprocity_exam)


def dot(v, w):
    return sum(a * b for a, b in zip(v, w, strict=True))


def mv(a, v):
    return [dot(row, v) for row in a]


def mm(a, b):
    columns = list(zip(*b, strict=True))
    return [[dot(row, col) for col in columns] for row in a]


def multiply(a, b, order=None):
    """Multiply coefficient lists in ascending order, optionally modulo t**order."""
    terms = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            terms[i+j] += x*y
    return terms[:order]


def evaluate(poly, x):
    return sum(c*x**k for k, c in enumerate(poly))


def order_at(poly, x):
    """Multiplicity of the root x of a nonzero polynomial in characteristic zero."""
    order = 0
    while poly and evaluate(poly, x) == 0:
        poly = [k*c for k, c in enumerate(poly) if k]
        order += 1
    return order


def det(a):
    (w, x), (y, z) = a
    return w * z - x * y


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def columns(p, multiplier=1):
    return [sum((y*y - multiplier*(x**3 - x)) % p == 0 for y in range(p))
            for x in range(p)]


def ap(p):
    return p - sum(columns(p))  # subtract the point at infinity on both sides


def counts(p, k):
    a = ap(p)
    s = [2, a]
    for _ in range(2, k+1):
        s.append(a*s[-1] - p*s[-2])
    return p**k + 1 - s[k]


def series(p, n):
    c = [1, ap(p)]
    for _ in range(2, n+1):
        c.append(c[1]*c[-1] - p*c[-2])
    return c[:n+1]


def eta_coefficients(limit):
    # q times product of (1-q^(4m))² and (1-q^(8m))². Descend so each
    # subtraction uses the previous coefficient list for this factor.
    coeff = [0, 1] + [0] * (limit-1)
    for step in (4, 8):
        for j in range(step, limit+1, step):
            for _ in range(2):
                for i in range(limit, j-1, -1):
                    coeff[i] -= coeff[i-j]
    return coeff


def flatten(terms, slot):
    rows = [[0] * 4 for _ in range(2)]
    for key, value in terms.items():
        rows[int(key[slot])][int(key[:slot] + key[slot+1:], 2)] = value
    return rows


def rank2(rows):
    a, b = rows
    if any(x*v != y*u for (x, y), (u, v) in permutations(zip(a, b), 2)):
        return 2
    return int(any(a) or any(b))


def roots(f, modulus):
    return [x for x in range(modulus) if not f(x) % modulus]


def foundations(check):
    """Check one small computation or counterexample per introductory page."""
    check(1, math.prod(p**k for p, k in zip((2, 3, 5), (1, 2, 1))) == 90, "90 = 2¹·3²·5¹")
    check(2, math.gcd(42, 18) == math.gcd(24, 18) == math.gcd(6, 18) == 6, "best length is 6")
    check(3, [2**k % 5 for k in range(1, 5)] == [2, 4, 3, 1] and 2**19 % 5 == 3,
          "Four circuits use sixteen arrows")
    check(4, roots(lambda x: 2*x-4, 6) == [2, 5] and not roots(lambda x: 2*x-3, 6),
          "x=2 and x=5")
    check(5, [a*b for a, b in zip((2, 8, 14), (3, 9, 15))] == [6, 72, 210]
          and all(i % 6 == 0 for i in (6, 72, 210)), "6, 72 and 210")
    check(6, [x for x in (0, 1, 2) if x == x**2 == x**3] == [0, 1], "2, 4 and 8 disagree")
    check(7, [1+sum((j+k) % 4 == j for j in range(4)) for k in (1, 2, 4)] == [1, 1, 5],
          "1, 1 and 5")
    a = [[2, 1], [0, 1]]

    def fee(x, y):
        u, v = mv(a, [x, y])
        return [u+1, v]

    check(8, mv(a, [3, 4]) == [10, 4] and fee(1, 1) == [4, 1]
          and [sum(pair) for pair in zip(fee(1, 0), fee(0, 1))] == [5, 1], "(5,1)")
    ident, shear = [[1, 0], [0, 1]], [[1, 1], [0, 1]]
    check(9, (trace(ident), det(ident)) == (trace(shear), det(shear)) == (2, 1)
          and mv(shear, [0, 1]) == [1, 1], "X²−2X+1")
    check(10, [(2*a % 2, a*a % 2) for a in (2, 3)] == [(0, 0), (0, 1)],
          "determinants are 0 and 1")

    check(11, [(3**(i+1)-3**i) for i in range(3)] == [2, 6, 18], "2, 6, and 18")
    check(12, Q(1, 100) == Q("0.01") and all(
        math.isclose(abs(n**(-7j)), 1) for n in range(1, 101)), "1/N = 0.01")

    def allowed(n):
        for p in (2, 3, 5, 7):
            while n % p == 0:
                n //= p
        return n == 1

    def base(n):
        for p in (2, 3, 5, 7, 11):
            if n % p == 0:
                while n % p == 0:
                    n //= p
                return p if n == 1 else None

    check(13, [allowed(i) for i in (81, 91, 121)] == [True, False, False], "81 = 3⁴ is present")
    check(14, [base(i) for i in (16, 18, 25)] == [2, None, 5], "there is no jump")
    check(15, [sum((-1)**k for k in range(j)) for j in range(1, 5)] == [1, 0, 1, 0]
          and Q(1, 1-(-1)) == Q(1, 2), "rational formula gives 1/2")
    z = .5+7j
    check(16, 1-z == .5-7j and 1-z.conjugate() == z, "1−s=½−7i")
    z = .25+7j
    orbit = {z, 1-z, z.conjugate(), 1-z.conjugate()}
    check(17, len(orbit) == 4 and all(x.real != .5 and 1-x in orbit for x in orbit),
          "Symmetry holds for that quartet")
    check(18, math.isclose(math.exp(math.log(2)), 2)
          and math.isclose(math.sqrt(18)/math.sqrt(9), math.sqrt(2)), "height grows by √2")
    check(19, [x for x in range(2, 11) if base(x)] == [2, 3, 4, 5, 7, 8, 9],
          "2, 3, 4, 5, 7, 8, and 9")
    check(20, allowed(12) and not allowed(11)
          and [n for n in range(8, 13) if base(n)] == [8, 9, 11], "jumps at 8, 9, and 11")

    check(21, all((y*y+x*y)-(x**4+x**3) == (y-x*x)*(y+x*x+x)
                  for x, y in product(range(-4, 5), repeat=2)), "(y−x²)(y+x²+x)")
    check(22, (2**3-2) % 5 == 1 and 2*(2**3-2) % 5 == 2, "also reduces to 2")
    check(23, (1j)**2 == (-1j)**2 == -1 and all(x*x >= 0 for x in range(-6, 7)),
          "Over ℂ the roots are i and −i")
    check(24, [roots(lambda x: x*x-24, p) for p in (5, 7)] == [[2, 3], []], "2 and 3")
    # For X = 4Z at infinity (Z = 0), remove the all-zero triple and normalize Y.
    check(25, {(Q(x, y), Q(y, y), 0) for x, y in product(range(-3, 4), repeat=2)
               if x == 0 and y} == {(0, 1, 0)}, "hence [0:1:0]")
    check(26, [(x, y) for x, y in product(range(3), repeat=2)
               if not (y*y-x**3-1) % 3 and not (3*x*x) % 3 and not 2*y % 3] == [(2, 0)],
          "Δ=−432")
    check(27, all(y**4+x*y == (x**3-x)**2+x*y for x, y in product(range(-3, 4), repeat=2)
                  if y*y == x**3-x) and [counts(p, 1) for p in (5, 7)] == [8, 8],
          "old expression is 1")
    check(28, multiply([1, 1], [0, 0, 1, -1]) == [0, 0, 1, 0, -1], "t²−t⁴")
    check(29, (1+2)**2 % 5 == 4 and (3-2)**3-(3-2) == 0, "9≡4")
    check(30, [len(roots(lambda y: y*y-x**3-1, 5)) for x in range(5)] == [2, 0, 2, 0, 1],
          "column counts are 2, 0, 2, 0, 1")

    def times(z, w):
        a, b = z
        c, d = w
        return ((a*c-b*d) % 3, (a*d+b*c) % 3)

    pairs = list(product(range(3), repeat=2))
    check(31, times((1, 1), (2, 1)) == (1, 0) and 3**2 % 9 == 0, "2+i")
    check(32, sum(times(y, y) == (0, b) for (a, b), y in product(pairs, repeat=2)) == 15,
          "3+6+6=15")
    check(33, [counts(p, 2) for p in (5, 7)] == [32, 64], "extension count of 64")
    check(34, (64-16)//4 == 12 and (64-16) % 4 == 0, "12 such orbits")
    check(35, 7+1-5 == 3 and det([[0, -7], [1, 3]]) == 7, "1−3T+7T²")
    check(36, [counts(7, k) for k in (1, 2, 3)] == [8, 64, 344], "N₃=344")
    check(37, abs(6-12) <= 2*math.sqrt(11) < abs(5-12), "A count of 5")
    check(38, ap(7) == 0 and counts(7, 1) == 8, "Z(T)=(1+7T²)")
    check(39, abs(1+7*(1j/math.sqrt(7))**2) < 1e-12 and all(
        1+7*x*x > 0 for x in (1, Q(1, 7))), "zeros ±i/√7")
    a = 7-sum(len(roots(lambda y: y*y-x**3-1, 7)) for x in range(7))
    check(40, a == -4 and 7**3+1-(a**3-3*7*a) == 324, "344−20=324")

    form = eta_coefficients(45)
    check(41, 1j/(1+1j) == (1+1j)/2, "i/(1+i)=(1+i)/2")
    check(42, (1+32j)**2 == -1023+64j, "−1023+64i")
    check(43, form[11] == ap(11) == 0, "a₁₁=0")
    check(44, evaluate([0, 0, 1, -1], 0) == 0 and evaluate([3, 1], 0) == 3, "q²−q³")
    check(45, form[15] == 0 and 3 % 5 != 0, "a₁₅=0")
    check(46, form[7] == 2*form[7] == 0 and form[1] == 1, "λ₇=0")
    check(47, (form[7], form[13]) == (ap(7), ap(13)) == (0, 6), "linear term −6T")
    check(48, multiply([1, 1], [1, -1, 1, -1], 4) == [1, 0, 0, 0], "1/(1+11⁻ˢ)")
    check(49, series(3, 2)[2]*ap(5) == form[45] == 6, "giving 6")
    check(50, ap(17) == form[17] == 2 and counts(17, 1) == 16, "18−16=2")
    check(51, [4 % 3**k == 31 % 3**k for k in (2, 3, 4)] == [True, True, False],
          "different residues modulo 81")
    check(52, [x for x in (41, 122, 203) if 2*x % 243 == 1] == [122], "representative is 122")
    check(53, 57**2+1 == 26*125 and 57 % 25 == 7, "3250 = 26·125")
    check(54, (1+2)*3**2 == 27 and (1+2) % 3 == 0, "layer 2 vanishes")
    check(55, 108**2-2 == 34*343 and 108 % 49 == 10, "108²−2=34·343")
    check(56, roots(lambda x: x*x, 27) == [0, 9, 18], "0, 9, and 18 work")
    check(57, multiply([2, 1], multiply([2, 1], [2, 1])) == [8, 12, 6, 1], "8+12t+6t²")

    check(58, [(x-x**3)//3 for x in (1, 4, 7)] == [0, -20, -112], "0, −20 and −112")
    check(59, [Q(x-8, 3) for x in (5, 6, 8)] == [-1, Q(-2, 3), 0], "−1, −2/3 and 0")
    check(60, (1+3j)**4 == 28-96j and 18 % 9 == 0 and 18 % 27 != 0, "28−96i")

    swap = [[0, 1], [1, 0]]
    check(61, mv(swap, mv([[1, 1], [1, -1]], [2, 1])) == [1, 3], "gives (1,3)")
    cycle = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    check(62, trace(cycle) == 0 and mv(cycle, [1]*3) == [1]*3, "fixed space has dimension one")
    check(63, sum(z*w for z, w in product((1, 1, -1), (-1,))) == -1, "−1−1+1=−1")
    check(64, [a*a*2 for a in (-1, 2)] == [2, 8], "second squares to 8")
    check(65, Q(45, 14) == Q(3**2*5, 2*7), "only 2 and 7 have negative valuations")
    v = [1, 0]
    check(66, mv([[-2, 0], [0, 3]], v) == [-2, 0] and rank2([v, mv(swap, v)]) == 2,
          "first image (−2,0)")
    a = [[0, -5], [1, -2]]
    check(67, mm(swap, mm(a, swap)) == [[-2, 1], [-5, 0]]
          and (trace(a), det(a)) == (-2, 5), "det(I−TA)=1+2T+5T²")
    check(68, [ap(p) for p in (5, 7, 13)] == [-2, 0, 6] and ap(13) != 4, "proposed 4")
    check(69, sum((1, -1, 1)) == 1 and trace(mm(swap, swap)) == 2, "trace 2")
    check(70, form[17] == ap(17) == 2 and multiply([1, 2], [1, -2, 17], 2) == [1, 0],
          "1−2T+17T²")

    check(71, multiply([-1, 1], [1, 1]) == [-1, 0, 1] and evaluate([1, 1], 1) == 2,
          "t+1 takes the value 2")
    check(72, [roots(lambda x: x*x+1, p) for p in (3, 5)] == [[], [2, 3]], "(t−2)(t−3)")
    check(73, multiply([-1, -1], [-1, 1, -1]) == [1, 0, 0, 1], "1+u³")
    check(74, all(mm([[1, 0], [x, 1]], [[1, 0], [-x, 1]]) == ident for x in range(-4, 5))
          and det([[0, 0], [0, 1]]) == 0, "determinant t")
    check(75, all(x*(Q(2, x)+3) == 2+3*x for x in range(1, 7)), "t(2/t+3)=2+3t")
    check(76, [a-b for a, b in zip([3, 2, 0, 1], [0, 2, 0, 1])] == [3, 0, 0, 0],
          "(3t⁻¹,0)")
    check(77, 1j**3 == -1j and (-1j)**3 == 1j, "t−i")
    lines = [(1, 0), (0, 1), (1, 1)]
    check(78, sum(a == b for a, b in lines) == 1 and (3**2-1)//(3-1) == 4, "four choices")
    check(79, multiply([1, 1], [1, -1]) == [1, 0, -1], "1−T²")
    check(80, dot([1, -1, -1], [2, 1, 1]) == 0 and 2-1 == 1, "2−1−1=0")
    check(81, mv(swap, [1, -1]) == [-1, 1] and mm(swap, swap) == ident, "(−1,1)")
    check(82, all(z**2*Q(1, z) == z for z in (-2, -1, 1, 2)), "z²z⁻¹=z")
    check(83, len(set(product(range(2), range(3)))) == 6, "2×3=6")
    check(84, 6+2 == 2*(3+1) and 6*2 == 2**2*3*1, "12(dz)²=3(dw)²")
    check(85, [[x for x in range(-2, 3) if x*x == t] for t in (4, 1, 0)]
          == [[-2, 2], [-1, 1], [0]], "−2 and 2, then −1 and 1")
    check(86, det([[2, 1], [0, 2]]) == 4 and rank2([[0, 1], [0, 0]]) == 1, "(λ−2)²")
    check(87, [dot([1, 0, 0, 1], [c, 0, 0, -1]) for c in (1, 2)] == [0, 1], "2−1=1")
    check(88, multiply([-2, 1], [2, 1]) == [-4, 0, 1], "polynomial λ²−4")
    check(89, all(math.isclose(math.cos(4*math.pi*x), 1) for x in (0, .5, 1))
          and math.cos(math.pi) == -1, "two full cycles")
    check(90, all(multiply([-1-t, 1], [-1+t, 1]) == [1-t*t, -2, 1] for t in range(-4, 5)),
          "λ−1−t and λ−1+t")

    check(91, {(i, 1-i, i) for i in (0, 1)} == {(0, 1, 0), (1, 0, 1)},
          "first and third labels agree")
    check(92, len(set(product((0, 1), repeat=3))) == 8 and len({(i,)*3 for i in (0, 1)}) == 2,
          "eight possible index triples")
    check(93, mm([[1, 0], [0, 2]], swap) == [[0, 1], [2, 0]], "2 at (1,0)")
    check(94, [2*math.log2(a)+3*math.log2(b) for a, b in ((2, 4), (4, 4), (2, 8))]
          == [8, 10, 11], "2×1+3×3=11")
    check(95, [Q(3, 2)*n for n in (1, 2, 3)] == [Q(3, 2), 3, Q(9, 2)], "cost 9/2")
    check(96, (2**3, Q(2)**-3) == (8, Q(1, 8)), "8 and 1/8")
    check(97, math.isclose(3*math.log(2)+2*math.log(3), math.log(72)), "log 72")
    check(98, [d for d in (7, 8, 9) if 1 < 2 and 2*(2*2) < d] == [9], "only D=9")
    check(99, [math.log2(n*n)/n for n in (2, 4, 8, 16, 32)] == [1, 1, .75, .5, 10/32],
          "10/32")
    check(100, (3+4+math.hypot(3, 4))/2 == 6 and max(0, 3, 1)-min(0, 3, 1) == 3,
          "(3+4+5)/2=6")


def arithmetic(check):
    check(101, columns(11) == [1,1,0,0,2,0,2,0,2,2,1] and ap(11) == 0, "N₁₁=12")
    m = [[0, -7], [1, ap(7)]]
    check(102, trace(m) == 0 and det(m) == 7, "x²+7")
    m = [[0, -11], [1, 3]]
    check(103, [1, -trace(m), det(m)] == [1, -3, 11] and
          multiply([1, -trace(m), det(m)], [1, 3], 2) == [1, 0], "1−3T+11T²")
    check(104, series(7, 4) == [1, 0, -7, 0, 49], "0,−7,0,49")
    check(105, counts(7, 2) == 64 and series(7, 2)[2] == -7, "49+1−(−14)=64")
    check(106, [counts(5, k) for k in (2, 3, 4)] == [32, 104, 640], "152 cycles")
    check(107, [(n-counts(5, 2)) % 4 for n in (638, 640)] == [2, 0], "606 and 608")
    swapped = mm([[0, -5], [1, -2]], [[0, 1], [1, 0]])
    check(108, (trace(swapped), det(swapped)) == (-4, -5), "determinant is −5")
    v = [[1, -2], [0, 1]]
    check(109, mm(v, mm(mm(v, v), mm(v, v))) == [[1, -10], [0, 1]], "x−10y")
    check(110, (ap(13), series(13, 2)[2], (counts(13, 2)-8)//2) == (6, 23, 76), "76 new pairs")
    check(111, dot([1, 2], mv([[1, 2], [0, 4]], [3, 1])) == 13, "totaling 13")
    check(112, dot([3, -1, 2, 0], [1, 1, 0, 2]) == 2, "3−1+0+0=2")
    check(113, mv([[1, 0], [2, 1], [5, 2]], [1, -2]) == [1, 0, 1], "x−2y")
    check(114, [2+x if i in (0, 3) else x for i, x in enumerate([1, 2, 3, 1])] == [3, 2, 3, 3],
          "(3,2),(3,3)")
    check(115, [rank2(flatten({"000": 1, "101": 1}, i)) for i in range(3)] == [2, 1, 2], "2,1,2")
    check(116, [x*y for x, y in product((2, 1), (1, 0))] == [2, 0, 1, 0], "(2,0,1,0)")
    check(117, rank2([[1, 1], [2, 2]]) == 1 < rank2([[1, 0], [0, 1]]), "equal columns")
    check(118, all(det([[t, s], [s, 0]]) == -s*s and det([[s, 0], [0, t]]) == s*t
                   for t, s in product(range(-3, 4), repeat=2)),
          "determinant is st")
    t = Q(1, 10)
    errors = [t**(sum(bits)-1) if sum(bits) > 1 else 0 for bits in product((0, 1), repeat=3)]
    check(119, dot(errors, errors) == Q(301, 10000), "0.0301")
    f = flatten({"001": 1, "011": 2, "110": 4}, 0)
    check(120, det([r[1:3] for r in f]) == 4, "determinant is 4")


def precision_and_waves(check):
    check(121, all(z*z == -1 for z in (1j, -1j)), "two roots, i and −i")
    check(122, multiply([2, 3], [Q(1, 2), Q(-3, 4)], 2) == [1, 0], "b=−3/4")
    check(123, [(6-2*x)**2 for x in (1, 3)] == [16, 0], "square readings 16 and 0")
    check(124, ((-1)**2 + 3*(-1), 2*(-1)*4 + 3*4) == (-2, 4), "−2+4ε")
    check(125, mv([[4, -3], [3, 4]], [6, 8]) == [0, 50], "6u+8v=0")
    directions = [[0, k] for k in range(-4, 5)]
    check(126, all(multiply(y, y, 2) == multiply(multiply(x, x), x, 2) == [0, 0]
                   for x, y in product(directions, repeat=2)), "every direction allowed")
    check(127, all(multiply([0, 3, a], [0, 3, a], 3) == [0, 0, 9]
                   for a in range(-5, 6)), "b=9")
    check(128, multiply([1, 2], [1, -2, 4]) == [1, 0, 0, 8], "1+8x³")
    check(129, [roots(lambda x: x*x-c, 7) for c in (0, 2, 3)] == [[0], [3, 4], []],
          "splits at 3 and 4")
    check(130, [x for x in range(-10, 11) if x*x+6*x+5 == 0] == [-5, -1], "−5 and −1")
    check(131, [i for i in range(27) if i % 9 == 7] == [7, 16, 25], "7,16,25")
    check(132, [(x-68)//27 % 3 for x in range(14, 81, 27)] == [1, 2, 0], "1,2,0")
    check(133, (8+2) % 9 == 1 and ((2+2) % 3, 2) == (1, 2), "1+2t")
    check(134, [(-2) % (3**k) for k in range(1, 5)] == [1, 7, 25, 79], "3,9,27,81")
    r = 1
    for _ in range(2):
        r *= 2 - 4*r
    check(135, r == -20 and r % 81 == pow(4, -1, 81) == 61, "4·61=244")
    check(136, roots(lambda x: x*x-2, 49) == [10, 39], "39+10=49")
    check(137, set(roots(lambda x: x*x, 81)) >= {0, 9, 18}
          and all(x % 81 != 9 for x in roots(lambda x: x*x, 243)), "3⁵=243")

    def delta(x):
        return (x-x**3)//3

    check(138, [x for x in range(2, 9, 3) if delta(x) % 3 == 2] == [5], "−40≡2")
    check(139, (2**3+3*(-2))**2 == 4**3+3*(-20) == 4, "(4,−20)")
    check(140, [roots(lambda x: x*x-7, m) for m in (3, 9, 27)] == [[1, 2], [4, 5], [13, 14]]
          and (delta(5)-delta(2)) % 3 == 1, "14+13=27")

    def wave(k):
        return [1j**(j*k) for j in range(4)]

    def restore(coeff):
        return [dot(wave(n), coeff) for n in range(4)]

    check(141, [z**4 for z in (2, -1j, 1)] == [16, 1, 1] and len(set(wave(-1))) == 4, "2⁴=16")
    check(142, dot(wave(1), wave(1)) == 0 and dot(wave(1), wave(-1)) == 4, "mean zero")
    check(143, restore([2, 2, 0, 2]) == [6, 2, -2, 2], "three remaining waves give 6")
    check(144, restore([v/4 for v in wave(-2)]) == [0, 0, 1, 0], "1/4,−1/4,1/4,−1/4")
    v = [2, 0, 2, 0]
    check(145, [(a+b)/2 for a, b in zip(v, v[1:]+v[:1])] == [1]*4, "four ones")
    check(146, restore([1, -1, 0, -1]) == [-1, 1, 3, 1], "−1,1,3,1")
    check(147, [k for k in range(1, 13) if (k-2) % 5 == 0] == [2, 7, 12], "2,7,12")
    check(148, math.lcm(*range(1, 18)) // math.lcm(*range(1, 13)) == 442, "log 442")
    check(149, all(abs(cmath.exp(2j*math.pi*math.log(x/5, 3))-1) < 1e-12 for x in (15, 45)),
          "15 and 45")
    check(150, math.lcm(*range(1, 9)) == 840 and
          [math.lcm(*range(1, n+1))//math.lcm(*range(1, n)) for n in [9, 16, 18]] == [3, 2, 1],
          "log 840")


def actions_and_places(check):
    r, s = [1, 2, 0], [1, 0, 2]
    check(151, [s[r[s[i]]] for i in range(3)] == [r[r[i]] for i in range(3)] == [2, 0, 1], "3,1,2")
    edges = [{0, 1}, {1, 2}, {2, 0}]
    fixed = [sum({g[i] for i in edge} == edge for edge in edges) for g in permutations(range(3))]
    check(152, Counter(fixed) == Counter({3: 1, 1: 3, 0: 2}), "3,1,0")
    v = [4, -1, 3]
    check(153, [Q(v[i]+v[s[i]], 2) for i in range(3)] == [Q(3, 2), Q(3, 2), 3], "(3/2,3/2,3)")
    standard = [x-1 for x in (3, 1, 0)]
    check(154, standard == [2, 0, -1], "(2,0,−1)")
    omega = cmath.exp(2j*math.pi/3)
    check(155, abs(1+omega+omega**2) < 1e-12 and abs(omega**3-1) < 1e-12, "ω²(1,ω,ω²)")
    sign = [1, -1, 1]
    weights = [1, 3, 2]
    check(156, dot([a*b for a, b in zip(sign, weights)], (3, 1, 0)) == 0, "multiplicity is zero")
    check(157, [a*b for a, b in zip(standard, sign)] == standard, "(2,0,−1)")
    a, b = Q(-1, 3), Q(2, 3)
    check(158, (a+2*b, a-b) == (1, -1), "b=2/3")
    adj = [[int(i != j) for j in range(3)] for i in range(3)]
    sq = mm(adj, adj)
    check(159, trace(mm(sq, sq)) == 18 and mm(sq, sq)[0][0] == 6, "16+2=18")
    mult = [dot([4, 0, 2], c) for c in ([1, 1, 1], sign, standard)]
    check(160, mult == [6]*3 and (sum([2, -1, 3, 3]), dot([1, 1, 2], [4, 1, 9])) == (7, 23),
          "4+1+18=23")

    check(161, roots(lambda x: x*x+1, 2) == [1] and
          [v % 2 for v in multiply([1, 1], [1, 1])] == [1, 0, 1], "root 1 with multiplicity two")
    nb = {}
    for n in range(1, 7):
        count = 2**n - sum(k*v for k, v in nb.items() if n % k == 0)
        nb[n] = Q(count, n)
    check(162, nb[6] == 9 and nb[4] == 3, "nine orbits of length six")
    check(163, sum(c == 1 for b, c in product(range(2), repeat=2)) == 2, "2B and C")
    check(164, sum(3**i for i in range(3)) == 13 and 3**2+1 == 10, "9+3+1=13")
    check(165, 1 + 3**3 == 28, "1+27=28")
    check(166, counts(7, 3) == 344, "1+343=344")
    f = eta_coefficients(245)
    check(167, [f[i] for i in (35, 49, 245)] == [0, -7, 14], "(−2)(−7)=14")
    check(168, f[25] == f[5]**2-5 and f[49] == f[7]**2-7 and f[35] == f[5]*f[7], "a₇²−7a₁=−7")
    twists = [a for a in range(1, 13) if not roots(lambda x: x*x-a, 13)]
    check(169, all(1 + sum(columns(13, a)) == 20 for a in twists), "twist 20 points")
    check(170, f[169] == series(13, 2)[2] == 23 and counts(13, 2) == 160, "76 degree-two places")

    num = [0, 1]
    den = multiply(multiply([-2, 1], [-2, 1]), [-2, 1])
    orders = [order_at(num, a) - order_at(den, a) for a in (0, 2)]
    check(171, orders + [len(den)-len(num)] == [1, -3, 2], "u²/(1−2u)³")
    check(172, not roots(lambda x: x*x+x+1, 2) and 2*2-1-3 == 0, "2,−1,−3")
    check(173, [2, 0, 1][::-1] == [1, 0, 2], "g(u)=2u²+1")
    check(174, rank2([[-1, 1, 0], [0, -1, 1]]) == 2 and all(sum(x) == 0 for x in
          ([-1, 1, 0], [0, -1, 1])), "x−1 and x(x−1)")
    check(175, {-1-k: v for k, v in enumerate([1, 2])} == {-2: 2, -1: 1}, "2x⁻²+x⁻¹")
    check(176, [i for i in range(4) if i >= 2] == [2, 3], "x² and x³")
    lines = {frozenset(((x*k) % 3, (y*k) % 3) for k in (1, 2))
             for x, y in product(range(3), repeat=2) if x or y}
    check(177, len(lines) == 4 and frozenset({(1, 2), (2, 1)}) in lines, "4 lines")
    # Bits encode 1 and u. Since u²=1+u, Frobenius maps a+bu to (a+b)+bu.
    check(178, [x ^ (x >> 1) for x in [2, 3]] == [3, 2], "(u+1)x²+ux")
    check(179, roots(lambda x: x-2, 5) == [2], "1/(x−2)")
    check(180, all((x-2)**2 * pow((x-3)**2, -1, 5) * (x-3)**2 * pow((x-2)**2, -1, 5) % 5 == 1
                   for x in (0, 1, 4)), "+2,−2,0")


def covers_and_costs(check):
    check(181, det([[0, 4], [8, 0]]) == 16 * det([[0, 1], [2, 0]]) == -32, "−2 instead of −32")
    check(182, [x for x in range(6) if x*x-4*x+3 == 0] == [1, 3], "μ²−4μ+3")
    check(183, [z*z-2 for z in (0, 1j, -1j, 2, -2)] == [-2, -3, -3, 2, 2], "roots are ±i")
    check(184, [order_at(p, 1) for p in ([0, -1, 0, 1], [1, -2, 1])] == [1, 2], "3·1²−1=2")
    check(185, [abs(cmath.exp(2j*math.pi*n/3) - 1) < 1e-10 for n in (1, 2, 3)]
          == [False, False, True], "exp(2πi/3)")
    check(186, all(det([[z, -x], [-1, z-3]]) == z*z-3*z-x
                   for z, x in product(range(-4, 5), repeat=2)), "z²−3z−x")
    a = [[1, 1], [-1, -1]]
    check(187, rank2(a) == 1 and mm(a, a) == [[0, 0], [0, 0]], "a+b=0")
    u, v = [1, 0, 1, 0], [0, 1, 0, 1]
    check(188, rank2([u, v]) == 2 and dot(u[:2], v[2:]) - dot(u[2:], v[:2]) == 0, "isotropic plane")
    check(189, all(mv([[0, 9], [1, 0]], [z, 1]) == [z*z, z] for z in (-3, 3)), "(−3,1)")
    check(190, all(-4*det([[0, 2*x+4], [1, 0]]) == 8*x+16 for x in range(-3, 3)), "8x+16")
    check(191, (2 + 3 + 5)/2 * math.log2(8) == 15, "5·log₂8=15")
    wires = list(product(range(4), range(4), range(8)))
    cut_ranks = [len({(triple[i], triple[j]) for triple in wires}) for i, j in
                 [(0, 2), (0, 1), (1, 2)]]
    check(192, cut_ranks == [32, 16, 32] and math.log2(math.prod(cut_ranks))/2 == 7, "32,16,32")
    terms = {entry for j in (2, 3, 4) for entry in permutations((1, j, j))}
    # Disjoint, nonempty row supports witness independence at every slot.
    for slot in (0, 1, 2):
        columns_seen = {x[:slot]+x[slot+1:] for x in terms}
        if len(columns_seen) != 9 or {x[slot] for x in terms} != {1, 2, 3, 4}:
            raise ValueError("193: support check failed")
    check(193, len(terms) == 9, "3+3·2=9")
    check(194, 1.5*math.log2(256)-math.log2(255)-1.5*math.log2(3) > 1.6, "greater than 1.6")
    check(195, Q(1)-8+Q(1, 16) == Q(-111, 16), "−111/16")
    check(196, (1+3*Q(1, 9))**2 < 2 < (1+3*Q(1, 6))**2, "16/9<2")
    check(197, all(math.isqrt(n)/n <= 1/math.sqrt(n) + 1e-12 and
                   n//10 * 10 <= n < (n//10+1)*10 for n in range(1, 1001)), "tends to 1/10")
    check(198, 3**4 * 5**2 == 45**2, "2 log 45")
    check(199, 2/(1+Q(1, math.isqrt(9))) == Q(3, 2), "log(3/2)")
    check(200, 6/2*math.log2(2) == 3 and math.log2(2**10)/10 == 1, "3n−o(n)")



def tensor_methods(check):
    basis = [[1, 0], [1, 2]]
    check(201, mv(basis, [3, 2]) == [3, 7], "3(1,1)+2(0,2)")
    row = mm([[3, -1]], basis)[0]
    check(202, row == [2, -2] and dot(row, [3, 2]) == 2, "2·3−2·2=2")
    check(203, dot([3, -1], [1, 1]) * dot([1, 2], [2, 0]) == 4, "2·2=4")
    scale = [[2, 0], [0, 3]]
    check(204, dot([1, 1], mv(mm(scale, scale), [1, 1])) == 13, "4+9=13")
    gram = mm([[1, 0], [1, 1]], [[1, 1], [0, 1]])
    check(205, mv(gram, [1, -1]) == [0, -1], "b₁−b₂=(0,−1)")
    check(206, mm([[2, -1]], [[1, 2], [0, 1]])[0][1] == 3, "2·2+(−1)·1=3")
    a = mm([[1], [2]], [[-2, 1]])
    check(207, trace(a) == 0 and mm(a, a) == [[0, 0], [0, 0]], "−2+2=0")
    check(208, mm([[2, -2, 1]], [[1, 0], [1, 1], [0, 2]]) == [[0, 0]], "2x−2(x+y)+2y=0")
    a = [[1,0,3,0], [0,2,0,4], [5,0,7,0], [0,6,0,8]]
    reduced = [[sum(a[2*i+j][2*i+k] for i in (0, 1)) for k in (0, 1)] for j in (0, 1)]
    check(209, reduced == [[8, 0], [0, 10]] and trace(reduced) == trace(a) == 18, "2+8=10")
    check(210, mv(gram, [1, 1]) == [2, 3] and dot([2, 1], [2, 1]) == 5, "squared length is 5")
    check(211, roots(lambda x: 2*x, 8) == [0, 4] and pow(3, -1, 8) == 3, "identity modulo 8")
    check(212, dot([4, 2], [-3, 7]) == 2, "1⊗14=1⊗2")
    check(213, 1j*1j == -1 and 1j*(1j).conjugate() == 1, "+1 for i⊗i")
    check(214, mm([[0, -1], [1, 0]], [[0, -1], [1, 0]]) == [[-1, 0], [0, -1]], "ℝ[x]/(x²+1)")
    check(215, [roots(lambda x: 3*x-1, p) for p in (3, 5)] == [[], [2]], "solution is x=2")
    check(216, {3*x % 8 for x in range(8)} == set(range(8)), "3M=M")
    check(217, math.gcd(12, 18) == 6 and (5*4) % math.gcd(12, 18) == 2, "20 modulo 6, or 2")
    check(218, 2 * math.gcd(6, 2) == 4, "four elements and dimension two")
    check(219, roots(lambda x: 3*x, 3) == [0, 1, 2], "kills every class")
    check(220, [1 + sum(n % p == 0 for n in [4, 9]) for p in (2, 3, 5)] == [2, 2, 1],
          "pair e,v survives")
    check(221, ((1-3)/2, (1+3)/2) == (-1, 2), "−1+2=1")
    check(222, multiply([1, 2], [1, -1]) == [1, 1, -2], "(1,1,−2)")
    coeff = [math.comb(4, i)*(-3)**i for i in range(5)]
    check(223, len(coeff) == 5 and coeff[2] == 54, "coefficient is 54")
    check(224, det([[2, 1], [1+4*2, 3+4]]) == 5, "5e₁∧e₂")
    check(225, det([[1, 2], [2, 4]]) == 0, "det C=0")

    def wedge(u, v):
        return [u[i]*v[j]-u[j]*v[i] for i, j in ((0, 1), (0, 2), (1, 2))]

    check(226, wedge([1, 2, 3], [2, 4, 6]) == [0, 0, 0], "All coordinates vanish")
    check(227, wedge([1, 1, 0], [0, 0, 1]) == [0, 1, 1], "(0,1,1)")
    check(228, sum(x*y for x, y in product((1, -2), repeat=2)) == 1 and 1-2+4 == 3, "sum to 3")
    check(229, dot([0, 1], mv([[0, 1], [1, 1]], [0, 1])) % 2 == 1, "B(e₂,e₂)=1")
    a = [[0, -13], [1, 6]]
    check(230, [trace(a)**2, trace(a)**2-det(a), det(a), trace(mm(a, a))] == [36, 23, 13, 10],
          "36,23,13,10")


def networks_and_varieties(check):
    check(231, sum(1 for _ in product(range(4), range(3), range(2))) == 24, "total of 24")

    def costs(i, j, k, l):
        return i*j*k+i*k*l, j*k*l+i*j*l

    check(232, (costs(2, 8, 3, 6), costs(6, 2, 8, 3)) == ((84, 240), (240, 84)), "2·8·3+6·2·3=84")
    check(233, mm([[0], [1]], [[1, -1, 2]]) == [[0, 0, 0], [1, -1, 2]], "one nonzero row")
    a, b, swap = [[1, 2], [0, 1]], [[3, 1], [1, 0]], [[0, 1], [1, 0]]
    check(234, mm(a, b) == mm(mm(a, swap), mm(swap, b)) == [[5, 1], [1, 0]], "2·1+1·3=5")

    def parity(bits):
        state = [1, 0]
        for bit in bits:
            if bit == "1":
                state = mv(swap, state)
        return state[0]

    check(235, [parity(x) for x in ("1101", "1111")] == [0, 1], "0 and 1")
    copies = [s for s in product(range(3), repeat=5) if all(x == s[0] for x in s)]
    check(236, len(copies) == len({s[:2] for s in copies}) == 3, "three constant strings")
    check(237, min(2*3, 2*2) == 4, "at most four")
    p0, p1 = [[1, 0], [0, 0]], [[0, 0], [0, 1]]
    check(238, [trace(mm(p0, mm(q, p0))) for q in (p0, p1)] == [1, 0], "trace is 1")
    check(239, [parity(x)+(len(set(x)) == 1) for x in ("011", "111", "010", "000")] == [1, 1, 0, 2],
          "sum gives 2")
    halves = list(product(range(2), repeat=2))
    accepted = [(a, b) for a, b in product(halves, repeat=2) if sum(a+b) == 2]
    supports = [{b for x, b in accepted if x == a} for a in ((0, 0), (0, 1), (1, 1))]
    check(240, len(accepted) == 6 and all(supports) and
          all(x.isdisjoint(y) for x, y in permutations(supports, 2)), "rank is at least three")

    check(241, math.hypot(2, 2, 2, 2)/10 == 4/10, "4/10=0.4")
    check(242, sorted(abs(x) for x in (-2, 5)) == [2, 5], "5 and 2")
    check(243, mm([[3, 4], [-4, 3]], [[3, -4], [4, 3]]) == [[25, 0], [0, 25]], "25 times the identity")
    check(244, mv([[0, -1], [3, 0]], [0, 1]) == [-1, 0], "true output is (−1,0)")
    check(245, math.hypot(3, 0) == math.hypot(0, 3) == 3, "residuals have norm 3")
    sv = [8, 4, 2, 1]
    check(246, [next(k for k in range(5) if dot(sv[k:], sv[k:]) <= tol**2 * dot(sv, sv))
                for tol in [Q(3, 10), Q(1, 10)]] == [2, 4], "0.85")
    check(247, Q((3*4)**2, 9) == 16, "144/9=16")
    t = Q(1, 20)
    check(248, 3*t*t+t**4 == Q(1201, 160000), "1201/160000")
    check(249, 3*5*Q(1, 10) == Q(3, 2), "at most 1.5")
    check(250, math.hypot(4, 3)/math.hypot(12, 4, 3) > 0.35 > 4/12, "5/13≈0.385")

    check(251, mm([[2], [4]], [[1, 3]]) == [[2, 6], [4, 12]], "(1,3),(2,6)")
    check(252, mm([[0], [5]], [[1, -2]]) == [[0, 0], [5, -10]], "[1:−2]")
    check(253, mm([[1], [2]], [[1, 2]]) == [[1, 2], [2, 4]], "[1:2]")
    check(254, 4*9 == 6**2 and 2*2*3 == 12, "mixed coefficient 12")
    check(255, det([[1, -3], [-3, 1]]) == -8, "1−9=−8")
    check(256, all(((2+h)**2 - 4)/h == 4+h for h in (Q(1, 10), Q(-1, 10))), "4+h")
    check(257, rank2(flatten({"100": 1, "001": -1}, 0)) == 2, "matrix rank is two")
    check(258, all((x+y)**2 - (x-y)**2 == 4*x*y for x, y in product(range(-3, 4), repeat=2)),
          "2xy=((x+y)²−(x−y)²)/2")
    u, v = [1, 0, 1, 2], [0, 1, 3, 4]
    a, b, c, d, e, f = [u[i]*v[j]-v[i]*u[j] for i in range(4) for j in range(i+1, 4)]
    check(259, a*f-b*e+c*d == 0 and [a, b, c, d, e, f] == [1, 3, 4, -1, -2, -2], "−2−3(−2)+4(−1)=0")
    check(260, all(rank2([[1, -t], [t, 1]]) == 1 for t in (1j, -1j)), "A+iB and A−iB")


def homology_and_local_data(check):
    check(261, mv([[0, 1, 0], [0, 0, 1]], [1, 0, 0]) == [0, 0], "precisely the x-axis")
    check(262, roots(lambda x: x % 4, 12) == [0, 4, 8], "0,4,8")
    check(263, all((3*a+3*b) % 6 == 3*((a+b) % 2) for a, b in product([0, 1], repeat=2)),
          "s([1])=[3]")
    boundary = [[-1, 0, -1], [1, -1, 0], [0, 1, 1]]
    check(264, mv(boundary, [1, 1, -1]) == [0, 0, 0], "column becomes (1,1,−1)")
    check(265, [6-(6-2)-faces for faces in (0, 1)] == [2, 1], "leaving dimension one")
    check(266, mv([[1,0,0,0], [0,1,1,1]], [2,3,-1,5]) == [2, 7], "(2,7,0,0)")
    check(267, 7-(5-1) == 3, "dim H₁=3")
    check(268, 4 % 4 == 0 and 4 % 8 != 0, "not an integer multiple of 8")
    check(269, roots(lambda x: 6*x, 4) == [0, 2], "kernel has two elements")
    check(270, [sum(i % p == 0 for i in [4, 6]) for p in (2, 3, 5)] == [2, 1, 0],
          "second direction responsible")
    check(271, 15-Q("25.2")*5/9 == 1, "15−14=1°C")
    check(272, mv([[1, 1, 0], [0, 1, 1], [1, 0, -1]], [3, -3, 3]) == [0, 0, 0], "(3,−3,3)")
    d = [[-1, 1, 0], [0, -1, 1], [1, 0, -1]]
    check(273, mv(d[:2]+[[-1, 0, 1]], [2, 5, 4]) == [3, -1, 2], "(3,−1,2)")
    check(274, mv(d, [0, 2, 0]) == [2, -2, 0], "(2,−2,0)")
    v = [2, 0, 2]
    lv = mv(mm(list(zip(*d[:2])), d[:2]), v)
    check(275, lv == [2, -4, 2] and dot(v, lv) == 8, "(2,−4,2)")
    check(276, mv(d, [0, 2, 2]) == [2, 0, -2] and dot([2]*3, [2]*3) == 12, "cost is 12")
    check(277, (1j**4, 1j**3*(-1j)) == (1, -1), "product −1")
    check(278, [i for i, p in enumerate(zip([1, -1], [1, 2])) if p == (1, 1)] == [0],
          "first coordinate line")
    check(279, trace([[1, 1], [0, 1]]) == 2 and rank2([[0, 1], [0, 0]]) == 1, "shear only one")
    check(280, -2*(-3)*Q(1, 6) == 1 and [i-1 for i in (3, 1, -1)] == [2, 0, -2], "close by 1/6")

    def chi(n):
        return (0, 1, 0, -1)[n % 4]

    def norms(n):
        m = math.isqrt(n)
        return sum(x*x + y*y == n for x, y in product(range(-m, m+1), repeat=2))

    check(281, (3+2j)*(3-2j) == 13, "3+2i and 3−2i")
    check(282, [(2+r) % 5 for r in roots(lambda x: x*x+1, 5)] == [4, 0], "4 and 0")
    check(283, roots(lambda x: x*x+1, 13) == [5, 8], "x−5 and x−8")
    check(284, chi(29)*chi(31) == chi(29*31) == -1, "split and inert")
    check(285, [len(roots(lambda x: x*x+1, p)) for p in [17, 19]] == [2, 0], "full trace is 0")
    check(286, [[norms(p**j)//4 for j in range(3)] for p in [5, 3]] == [[1, 2, 3], [1, 0, 1]],
          "1+2T+3T²")
    check(287, [norms(2**j)//4 for j in range(3)] == [1, 1, 1], "1+T+T²")
    check(288, [norms(n)//4 for n in [25, 9, 4, 225]] == [3, 1, 1, 3], "3·1=3")
    check(289, all(norms(n) == 4*sum(chi(d) for d in range(1, n+1) if n % d == 0)
                   for n in range(1, 101)), "giving eight pairs")
    check(290, norms(17) == 8 and norms(391) == 0 and (chi(17), chi(23)) == (1, -1), "norm 391")
    f = eta_coefficients(29)
    check(291, (ap(13), ap(19)) == (f[13], f[19]) == (6, 0), "19+1=20")
    check(292, math.isclose((2/math.sqrt(5))*math.sqrt(5), 2), "1+(2/√5)U+U²")
    alpha, beta = -1+2j, -1-2j
    check(293, (alpha+beta, alpha*beta) == (-2, 5), "−1±2i")
    check(294, 7-sum(columns(7)) == 7-sum(columns(7, 3)) == 0, "1+7T² is unchanged")
    x, y = 3+2j, 3-2j
    a, b, c = x*x, x*y, y*y
    check(295, (a+b+c, a*b+b*c+c*a, -a*b*c) == (23, 299, -2197), "13·23=299")
    vals = [a*b for a, b in product((1, 2), (3, 4))]
    check(296, (sum(vals), math.prod(vals)) == (21, 576), "determinant 576")
    check(297, abs(1/x+1/y-6/13) < 1e-10 and abs(1/(x*y)-1/13) < 1e-10, "1−(6/13)T+(1/13)T²")
    check(298, ap(29)**2-29 == 71, "100−29=71")
    levels = Counter(map(sum, product(range(4), repeat=2)))
    check(299, list(levels.values()) == [1, 2, 3, 4, 3, 2, 1] and max(levels) < 8 == 2*(2*2),
          "hypothesis 8<8 fails")
    check(300, (ap(17), ap(29)) == (f[17], f[29]) == (2, -10)
          and (counts(17, 2), counts(29, 2)) == (320, 800)
          and (counts(29, 2)-counts(29, 1))//2 == 380, "380 new pairs")


def proof_tools(check):
    """Pairings, finite spectra and universal constructions in Units 31–34."""
    heights = columns(5)
    check(301, heights[2]+heights[3] == 4 and ap(5) == -2, "The pair (2,3) contributes 4")
    weights = [3, 2, 1, 4, 7, -4, -1, -2]
    check(302, sum(weights) == sum(v for x, v in enumerate(weights) if x == (-x)%8) == 10,
          "3+7=10")
    counts6 = Counter(i*i % 6 for i in range(6))
    check(303, [counts6[i] for i in range(6)] == [1,2,0,1,2,0], "1,2,0,1,2,0")
    check(304, roots(lambda x: 2*x-1, 5) == [3] and not roots(lambda x: 2*x-1, 6),
          "Modulo 5 there is one solution, x=3")
    check(305, roots(lambda x: x*x-1, 8) == [1,3,5,7], "1,3,5,7 square to 1")
    coeff = [1]
    for _ in range(5):
        coeff = multiply(coeff, [1]+[0]*5+[1])
    coeff = [0]*3 + multiply(coeff, [1]+[0]*11+[-1])
    check(306, (coeff[25], coeff[27]) == (0,-5), "5−10=−5")
    check(307, all(not roots(lambda x: x*x-p, p*p)
                   and roots(lambda x: x*x-p*p, p*p) == list(range(0,p*p,p))
                   for p in (2,3,5,7,11)), "giving all p lifts")
    check(308, [b for b in range(-8,9) if rank2([[0,2,4],[0,3,b]]) == 1] == [6],
          "2b=4×3, hence b=6")
    cells = ["000","111","122"]
    columns_ = [key[0]+key[2] for key in cells]
    table = [[int(col[0]+str(row)+col[1] in cells) for col in columns_] for row in range(3)]
    check(309, columns_ == ["00","11","12"] and table == [[1,0,0],[0,1,0],[0,0,1]],
          "columns 00,11,12")
    weights = [1,3,5,-3,-1,2,4,-5,-4,-2]
    check(310, roots(lambda x: 4-2*x, 10) == [2,7] and sum(weights) == 0
          and [weights[2],weights[7]] == [5,-5], "2 and 7, with weights 5 and −5")

    check(311, multiply([0,1],[0,1]) == [0,0,1] and order_at([0,1],0) == 1,
          "Neither copy of t lies in (t²)")
    # A monomial x^i y^j dies modulo a coordinate ideal if a generator divides it.
    # Check the surviving monomials through degree four and the field example.
    monomials = {(i, j) for i in range(5) for j in range(5-i)}
    mod_x = {(i, j) for i, j in monomials if not i}
    mod_xy = {(i, j) for i, j in monomials if not i and not j}
    check(312, mod_xy == {(0, 0)} < mod_x == {(0, j) for j in range(5)}
          and (0, 1) in mod_x - mod_xy
          and all({a*b % 5 for b in range(5)} == set(range(5)) for a in range(1, 5)),
          "(x) is prime and is properly contained")
    def prime_ideals(n):
        return [d for d in range(2,n+1) if n%d == 0 and
                all((a*b)%d or not a%d or not b%d for a,b in product(range(n),repeat=2))]
    check(313, prime_ideals(6) == prime_ideals(12) == [2,3], "There are again two points")
    points = [(1,0),(0,2),(0,0)]
    check(314, [pt for pt in points if pt[0] == 0] == points[1:], "last two points have x-coordinate zero")
    check(315, all(not (set(roots(lambda t: t,p)) & set(roots(lambda t: t-1,p))) for p in (3,5,7)),
          "V(x) and V(x−1)")
    open_t = {x for x in range(7) if x != 0}
    open_shift = {x for x in range(7) if (x-1) != 0}
    check(316, open_t | open_shift == set(range(7))
          and open_t & open_shift == {x for x in range(7) if (x*(x-1)) % 7}
          and 2 in open_t & open_shift, "intersection contains (t−2)")
    check(317, sorted({x for k in range(12) for x in roots(lambda t: 2**k*t,12)}) == [0,3,6,9],
          "0,3,6,9 are killed by 4")
    poly = multiply([-1,1],[1,1])
    check(318, poly == [-1,0,1] and evaluate([1,1],1)==2 and evaluate([-1,1],-1)==-2,
          "At 1 the factor t+1 has value 2")
    check(319, roots(lambda x: x*x-x,10) == [0,1,5,6] and (5+3*6)%10 == 3,
          "5+3×6=23 gives the class 3")
    u = [[0,0,0],[1,0,0],[0,1,0]]
    check(320, mv(mm(u,u),[1,0,0]) == [0,0,1] and mm(mm(u,u),u)==[[0]*3]*3,
          "The square still sends 1 to u². The cube is zero.")

    f, g, h = [[1,1],[0,1],[1,0]], [[1,0,-1]], [[1],[2]]
    check(321, mm(mm(g,f),h) == mm(g,mm(f,h)) == [[2]]
          and mv(f,mv(h,[3])) == [9,6,3], "3↦(3,6)↦(9,6,3)↦6")
    check(322, all(mm([[a,b]],[[1,0],[0,0]])==[[a,0]] for a,b in product(range(-2,3),repeat=2)),
          "The pulled-back row is (a,0)")
    check(323, 5*dot([2,-1],[3,4]) == dot([10,-5],[3,4]) == 10, "5(6−4)=10")
    pairs = list(product((0, 1), "abc"))
    # Every map from a singleton picks out one record. Count lifts by both projections.
    def lifts(records):
        return Counter((row[0], row[1]) for row in records)

    hidden_bit = [(a, b, bit) for a, b in pairs for bit in (0, 1)]
    missing_pair = [(0, "a"), (0, "b"), (0, "c"), (1, "a"), (1, "c")]
    check(324, all(lifts(pairs)[p] == 1 and lifts(hidden_bit)[p] == 2 for p in pairs)
          and {p for p in pairs if not lifts(missing_pair)[p]} == {(1, "b")},
          "(1,b), which is absent")
    check(325, [x+y+x*y for x,y in [(1,0),(0,1),(1,1)]] == [1,1,3],
          "At (1,1) the first gives 2 and the second gives 3")
    check(326, [sum(a==b for a,b in product([1,1,2,3],tags))
                for tags in ([1,2,2],[1,2,2,3,3])] == [4,6], "bringing the total to six")
    def bad(u, v):
        return u*v+2
    check(327, bad(0,3)-bad(0,3)-bad(0,3)==-2, "2−2−2=−2")
    a, b = [[1,0],[0,1]], [[1,0],[0,2]]
    check(328, bool(det(a)*det(b)) and mv(a,[1,0])==mv(b,[1,0]) and a!=b, "1,2 both preserve e₁")
    check(329, mm(mm([[3,1]],[[1,0],[-1,2]]),[[2],[-1]])==[[2]], "4−2=2")
    check(330, mv([[1,3],[2,1]],[2,-1]) == mv([[2,3],[4,1]],[1,-1]) == [-1,3],
          "(2,4)−(3,1)=(−1,3)")

    check(331, [evaluate([1,0,1],x) for x in (-3,3)]==[10,10], "both primes contract to (t−10)")
    check(332, all(evaluate([-a,1],a)==0 for a in (Q(1,3),Q(-4,7),Q(2))), "t−a lies in the kernel")
    check(333, [x*x-y*y for x,y in [(2,-2),(2,3)]] == [0,-5], "second gives 4 and 9")
    check(334, {x*x for x in [1j,-1j]} == {-1}, "two roots i and −i")
    check(335, [(x*x, Q(1+x,2)) for x in (-1,1)] == [(1,0),(1,1)], "(−1,1) and (1,1)")
    poly = multiply(multiply([2,1],[2,1]),multiply([2,1],[1,-2,1]))
    check(336, [order_at(poly,x) for x in (-2,1)] == [3,2], "degrees 0,1,2, giving length three")
    check(337, multiply([0,1],[0,1],2)==[0,0] and evaluate([0,0,-1],1)==-1,
          "All directions have b=0")
    check(338, all(multiply([0,3,c],[0,3,c],3)==[0,0,9] for c in range(-3,4)), "For a=3 take d=9")
    check(339, [[x for x in range(-3,4) if x**3==t*x] for t in (1,0)] == [[-1,0,1],[0]],
          "Both fiber rings have dimension three")
    check(340, [[(x,x*x) for x in range(-5,6) if x*x==4*x+t] for t in (0,-4,-5)]
          == [[(0,0),(4,16)],[(2,4)],[]], "At −4 the only point is (2,4)")



def chart_and_limit_examples(check):
    """Chart changes and numerical versus coefficientwise limits."""
    check(341, 1+(3-2)+(2-1) == 1+(3-1) == 3, "Both routes give 3")
    local = [dict(a=3,b=7),dict(b=7,c=4)]
    check(342, [list(d.values()) for d in local] == [[3,7],[7,4]]
          and list((local[0] | local[1]).values()) == [3,7,4], "unique result is (3,7,4)")
    check(343, all(x*x > 0 and x != abs(x) for x in (Q(-1,2**k) for k in range(1,11))),
          "Their values agree but their germs differ")
    check(344, multiply([0,1],[-3,1]) == [0,-3,1] and multiply([2,-1],[-3,1]) == [-6,5,-1],
          "Half gives h=x−3")
    check(345, (Q(-6,2), Q(2,-6)) == (-3,Q(-1,3)), "t=−3 and s=−1/3")
    p = [4,-3,5]
    check(346, evaluate(p,2)==4*evaluate(p[::-1],Q(1,2))==18 and p[-1]==5,
          "Q(1/2)=9/2")
    check(347, all((t**3-t)%3 == 0 for t in range(3)) and evaluate([1,0,-1],0)==1,
          "Q(s)=1−s²")
    def remainder(d, coeffs):
        return {i:v for i,v in coeffs.items() if d<i<0}
    check(348, remainder(-2,{0:3,-1:2,-3:7}) == {-1:2}, "remaining class is 2t⁻¹")
    space = set(range(-10,11))
    def chart_counts(d):
        first = {i for i in space if i>=0}
        second = {i for i in space if i<=d}
        return len(first & second), len(space-first-second)
    check(349, [chart_counts(d) for d in [-6,-5]] == [(0,5),(0,4)] and
          all(dot(chart_counts(d),(1,-1))==d+1 for d in range(-9,10)), "(0,5) and (0,4)")
    check(350, remainder(-5,{2:1,-1:4,-3:-2,-6:6}) == {-1:4,-3:-2}
          and chart_counts(-5)==(0,4), "h⁰=0, h¹=4")

    def error(z, n):
        return 1/(1-z)-sum(z**j for j in range(n+1))
    check(351, error(Q(1,3),4)==Q(1,162)<Q(1,100)<error(Q(1,3),3)==Q(1,54),
          "At N=4 it is 1/162")
    check(352, error(Q(1,2),5)==Q(1,32) and error(Q(1,2),6)==Q(1,64),
          "2⁻⁶=1/64")
    # A discrete average is exact here. These polynomials have degree below the sample count.
    angles = [cmath.exp(2j*math.pi*i/8) for i in range(8)]
    check(353, abs(sum(evaluate([2,3,5],z/2)/z for z in angles)/8 - 1.5)<1e-12 and
          abs(sum(evaluate([2,3,-4],z/3)/z**2 for z in angles)/8 + 4/9)<1e-12,
          "Divide −4/9 by 1/9 to get −4")
    check(354, [z.conjugate()/z for z in (1+0j,1j)] == [1,-1],
          "1 along the real axis and −1 along the imaginary axis")
    check(355, (order_at([0,0,1,Q(1,2)],0),order_at([0,0,1,Q(1,2)],-2)) == (2,1),
          "a crossing at −2 and contact at zero")
    check(356, abs(sum(n*(n-1)*0.5**(n-2) for n in range(2,100)) - 16)<1e-12, "second equals 16")
    check(357, 2/math.sqrt(9999)>1/50>=2/math.sqrt(10000), "N=10000")
    check(358, [n for n in range(11,19) if any(n%p==0 for p in (7,11,13,17))]
          == [11,13,14,17], "11, 13, 14 and 17 are missing")
    check(359, sum(dot(flags,range(1,7))==6 for flags in product([0,1],repeat=6))==4,
          "{3,2,1}, giving 4")
    coeff = [1]
    for j in range(5):
        coeff = multiply(coeff,[1]+[0]*(2**j-1)+[1])
    check(360, coeff==[1]*32 and error(Q(1,2),7)==Q(1,128)
          and error(Q(1,2),15)==Q(1,32768), "with four it is 1/32768")


def character_examples(check):
    """Compare complete sign tables, double counts and finite group actions."""
    def sign(b,p):
        # Decide by testing actual roots, independently of the sign laws.
        return sum((y*y-b)%p==0 for y in range(p))-1
    check(361, [x*x%11 for x in range(1,6)] == [1,4,9,5,3]
          and roots(lambda x:x*x-3,11)==[5,6], "inputs 5 and 6 both square to 3")
    check(362, [sign(b,11) for b in (6,8,9,48,54)]==[-1,-1,1,1,-1],
          "48 leaves 4 and 54 leaves 10")
    check(363, math.factorial(6)%13 == 5 and 25%13 == 12
          and not roots(lambda x:x*x+1,19), "720 leaves 5 modulo 13")
    check(364, columns(5)==[1,1,2,2,1] and [1+sign(x**3-x,5) for x in range(5)]==columns(5),
          "1,1,2,2,1 for a total of 7")
    check(365, sum(sign(4*x+3,11) for x in range(11))==0
          and sum(sign(x*x,11) for x in range(11))==10, "total is 10")
    check(366, all(sum(sign(x*x-a,11) for x in range(11)) == (-1 if a else 10)
                   for a in range(11)), "11+11−1=21 pairs")
    corr = Counter(sign(x,11)*sign(x+4,11) for x in range(11))
    check(367, corr == {1:4, -1:5, 0:2}, "four are matches and five are opposites")
    check(368, sum(1+sign(x**7+3*x**3+2*x,19) for x in range(19))==19
          and sum(1+sign(x**3+x,5) for x in range(5))==3, "there are 19 affine solutions")
    check(369, [sum(columns(13,c)) for c in (1,2)] == [7,19]
          and [sum(columns(5,c)) for c in (1,2)]==[7,3], "26−7=19 affine points")
    check(370, sum(1+sign(x**9-4*x**5+6*x,31) for x in range(31))==31
          and sum(columns(5))==7, "The total is 31")

    triple = [7,-2,4]
    avg = [Q(sum(row),3) for row in zip(*(triple[i:]+triple[:i] for i in range(3)))]
    check(371, avg==[3,3,3] and [a-b for a,b in zip(triple,avg)]==[4,-5,1],
          "difference is (4,−5,1)")
    r, q = [[1,0],[0,-1]], [[1,3],[0,0]]
    check(372, mm(mm(r,q),r) == [[1,-3],[0,0]], "RQR sends (x,y) to (x−3y,0)")
    check(373, [(a,b) for a,b in product(range(2),repeat=2) if (a or b) and (a,b)==(b,a)]
          == [(1,1)], "diagonal through (1,1) is the only stable line")
    check(374, roots(lambda c: 2*c,2)==[0,1] and roots(lambda c: 2*c,5)==[0],
          "The equation is c=−c")
    j = [[0,-1],[1,0]]
    check(375, all(mv(j,[1,-z]) == [z,1] for z in (1j,-1j)), "(1,−i) and (1,i)")
    check(376, [dot([1,-1],v) for v in ([5,2],[2,5])] == [3,-3], "3 at (5,2) and −3")
    b, c = [[2,1],[0,3]], [[4,0],[1,-1]]
    diag = [mm(mm(b,[[int((i,j)==(x,y)) for j in range(2)] for i in range(2)]),c)[x][y]
            for x,y in product(range(2),repeat=2)]
    check(377, diag==[8,-2,12,-3] and sum(diag)==trace(b)*trace(c)==15, "(2+3)(4−1)=15")
    check(378, [Q(dot([7,-1],v),2) for v in ([1,1],[1,-1])]==[3,4], "3−4=−1")
    fixed = [sum(i==j for i,j in enumerate(perm)) for perm in permutations(range(3))]
    plane = [x-1 for x in fixed]
    check(379, Counter(plane)=={2:1,0:3,-1:2} and dot(plane,plane)==6
          and dot(fixed,fixed)==12, "(9+3+0)/6=2")
    cube = [x**3 for x in plane]
    characters = [[1]*6,[1 if n!=1 else -1 for n in fixed],plane]
    check(380, [Q(dot(cube,chi),6) for chi in characters]==[1,1,3]
          and dot([1,1,3],[1,1,2])==8, "1+1+3·2=8")



def polynomial_and_prime_examples(check):
    """Compute the two recurrences, then compare counts to independent product coefficients."""
    a = [[0,-3],[1,2]]
    check(381, mm(mm(a,a),a) == [[-6,-3],[1,-4]], "rows are (−6,−3) and (1,−4)")
    j = [[2,1],[0,2]]
    check(382, mv(mm(mm(j,j),j),[0,1]) == [12,8], "to (12,8)")
    companion = [[0,-5],[1,-2]]
    powers = [[[1,0],[0,1]]]
    for _ in range(4):
        powers.append(mm(powers[-1],companion))
    check(383, list(map(trace,powers)) == [2,-2,-6,22,-14], "2,−2,−6,22,−14")
    check(384, multiply([1,2,5],[1,-2,-1,12],4)==[1,0,0,0], "1−2T−T²+12T³")
    check(385, sum(2**i * 2**(3-i) for i in range(4)) == 32
          and trace(mm(mm(j,j),j))==16, "giving 32")
    check(386, multiply([1,0,7],[0,0,-14,0,98],5)==[0,0,-14,0,0], "0,−14,0,98")
    check(387, [counts(5,k) for k in [1,2,3]]==[8,32,104], "N₃=125+1−22=104")
    n1,n2,n3,n4 = (counts(5,k) for k in range(1,5))
    check(388, [(n2-n1)/2,(n3-n1)/3,(n4-n2)/4]==[12,32,152], "(640−32)/4=152")
    check(389, (series(3,6)[-1],counts(3,6))==(-27,784), "729+1+54=784")
    check(390, (series(11,2)[-1],counts(11,2),counts(11,4))==(-11,144,14400)
          and (counts(11,4)-counts(11,2))/4==3564, "(14400−144)/4=3564")

    def is_prime(n):
        return n>1 and all(n % d for d in range(2,math.isqrt(n)+1))
    check(391, 4*3*7*11*19-1==5*3511 and is_prime(3511) and 3511%4==3, "17555=5·3511")
    def singular(p, slope):
        return [(x,y) for x,y in product(range(p),repeat=2) if (y*y-x**3+slope*x)%p==0
                and (2*y)%p==0 and (slope-3*x*x)%p==0]
    check(392, singular(2,1)==[(1,0)] and all(not singular(p,1) for p in (3,5,7,11))
          and not singular(5,4), "The coefficient 3 vanishing is harmless")
    triples = [(x,y,0) for x,y in product(range(11),repeat=2) if (x or y) and x**3%11==0]
    normalized = {tuple(c * pow(y, -1, 11) % 11 for c in (x, y, z)) for x, y, z in triples}
    check(393, len(triples) == 10 and normalized == {(0, 1, 0)},
          "ten legal representatives and one projective point")
    check(394, Counter(columns(23))=={0:10,1:3,2:10} and ap(23)==0, "exactly ten columns have two heights")
    coeffs = eta_coefficients(127)
    check(395, [coeffs[k] for k in (1,5,9,13)]==[1,-2,-3,6], "b₁₃=6")
    check(396, all(not v for i,v in enumerate(coeffs) if i%4!=1)
          and (coeffs[103],coeffs[104])==(0,0), "forces b₁₀₃ and b₁₀₄ to vanish")
    check(397, ap(19)==coeffs[19]==0 and series(19,4)==[1,0,-19,0,361]
          and evaluate([1,0,19],Q(1,19))==Q(20,19), "1−19T²+361T⁴")
    check(398, series(23,2)[-1]==-23 and counts(23,2)==576
          and multiply([1,46,529],[1,-23])==[1,23,-529,-12167], "529+1+46=576")
    check(399, ap(5)==coeffs[5]==-2 and ap(13)==coeffs[13]==6
          and [(x**3-x)%13 for x in range(2,7)]==[6,11,8,3,2], "trace is 6 and the denominator 1−6T+13T²")
    # A finite regression suite for the two computations. The general proof is in lesson 400.
    family = [p for p in range(3,len(coeffs),4) if is_prime(p)]
    check(400, all(ap(p)==0==coeffs[p] and counts(p,2)==(p+1)**2 for p in family)
          and counts(43,1)==44 and series(43,2)==[1,0,-43], "21 pairs give 42 points")


def prime_list(limit):
    return [p for p in range(3, limit + 1, 2)
            if all(p % d for d in range(3, math.isqrt(p) + 1, 2))]


def square_signs(p):
    squares = {x*x % p for x in range(1, p)}
    return [0] + [1 if t in squares else -1 for t in range(1, p)]


def quartic_weights(p, generator):
    """Powers of the given generator label field elements by fourth roots of unity."""
    powers = [pow(generator, i, p) for i in range(p-1)]
    if (p-1) % 4 or len(set(powers)) != p-1:
        raise ValueError("Need a generator at a prime congruent to 1 modulo 4")
    weights = [0] * p
    for i, t in enumerate(powers):
        weights[t] = (1, 1j, -1, -1j)[i % 4]
    return weights


def jacobi_terms(p, generator):
    chi = square_signs(p)
    psi = quartic_weights(p, generator)
    return [psi[t] * chi[(1-t) % p] for t in range(p)]


def norm_pairs(n):
    """Positive odd coordinate and nonnegative half of the even coordinate."""
    return [(u, v) for u in range(1, math.isqrt(n)+1, 2)
            for v in range(math.isqrt(n-u*u)//2+1) if u*u + 4*v*v == n]


def signed_trace_examples(check):
    def orbit(x, p):
        inverse = pow(x, -1, p)
        return {x, p-x, inverse, p-inverse}

    check(401, columns(5) == [1,1,2,2,1] and ap(13) == 6
          and [(5*(-1)**i % 13, 4*5**i % 13) for i in (1,2)] == [(8,7),(5,9)],
          "first image is (8,7), then (5,9)")
    heights = columns(17)
    check(402, orbit(5,17) == {5,7,10,12} and sum(heights[x] for x in orbit(5,17)) == 8
          and sum(heights[x] for x in orbit(2,17)) == 0, "5,12,7,10")
    points = [(x,y) for x in (4,13) for y in range(17) if (y*y-x**3+x) % 17 == 0]
    check(403, points == [(4,3),(4,14),(13,5),(13,12)], "At 13 they are 5 and 12")
    ordinary = {frozenset(orbit(x,29)) for x in range(2,28) if (x*x+1) % 29}
    heights = columns(29)
    sizes = Counter(sum(heights[x] for x in group) for group in ordinary)
    check(404, sizes == {0:2,8:4} and sum(heights)+1 == 40, "(40−8)/8=4")
    check(405, [ap(p) for p in (29,41,53)] == [-10,10,14]
          and counts(53,1) == 40, "N₅₃=54−14=40")
    check(406, norm_pairs(13) == [(3,1)] and norm_pairs(17) == [(1,2)]
          and norm_pairs(29) == [(5,1)], "u=5 and v=1")
    check(407, [a*pow(b,-1,29) % 29 for a,b in [(5,2),(2,5)]] == [17,12]
          and det([[5,2],[-2,5]]) == 29, "5·5−2·(−2)=29")
    check(408, norm_pairs(37) == [(1,3)] and norm_pairs(65) == [(1,4),(7,2)]
          and det([[1,8],[7,4]]) == -52, "Their determinant is −52")
    check(409, [counts(p,2) for p in (29,41,53)] == [800,1664,2720]
          and (7+2j)**2 + (7-2j)**2 == 90, "2810−90=2720")
    check(410, ap(73) == -6 and counts(73,1) == 80 and norm_pairs(73) == [(3,4)],
          "1+6T+73T²")

    psi = quartic_weights(13,2)
    check(411, [psi[i] for i in (6,10,8)] == [1j,-1,-1j] and 1j**6 == -1,
          "60≡8")
    signs = square_signs(17)
    check(412, [sum(signs[x] for x in range(17) if x*x % 17 == t)
                for t in (9,13,3)] == [-2,2,0], "totals are −2, 2 and 0")
    check(413, Counter(columns(17)) == {0:8,1:3,2:6} and sum(jacobi_terms(17,3)).real == -1,
          "2·6+3+1=16")
    check(414, [sum(jacobi_terms(p,g)) for p,g in [(5,2),(13,2),(17,3)]]
          == [1+2j,-3+2j,-1+4j]
          and Counter(jacobi_terms(17,3)) == {1:3,-1:4,1j:6,-1j:2,0:2}, "J=−1+4i")
    check(415, [sum(z**k for z in psi[2:]) for k in (3,4)] == [-1,11],
          "Removing 1 leaves −1")
    phases = [sum(cmath.exp(2j*math.pi*c*y/7) for y in range(1,7)) for c in (14,-3)]
    check(416, abs(phases[0]-6) < 1e-12 and abs(phases[1]+1) < 1e-12,
          "sums are 6 and −1")

    def gauss(values):
        return sum(z*cmath.exp(2j*math.pi*k/len(values)) for k,z in enumerate(values))

    chi = square_signs(13)
    pair = [a*b for a,b in zip(psi, chi)]
    check(417, all(abs(abs(gauss(c))**2-13) < 1e-12 for c in (psi,chi,pair))
          and abs(gauss([0,1,1,1,1])+1) < 1e-12, "12+1=13")
    sign5 = square_signs(5)
    check(418, abs(gauss(psi)*gauss(chi)-sum(jacobi_terms(13,2))*gauss(pair)) < 1e-12
          and sum(sign5[x]*sign5[-x] for x in range(5)) == 4
          and sum(sign5[x]*sign5[1-x] for x in range(5)) == -1, "giving 4+1=5")
    check(419, sum(jacobi_terms(29,2)) == 5+2j and counts(97,1) == 80
          and ap(97) == 18, "N₉₇=98−18=80")
    check(420, Counter(jacobi_terms(37,2)) == {1:9,-1:8,1j:6,-1j:12,0:2}
          and ap(89) == 10 and counts(89,1) == 80, "1−10T+89T²")


def theta_terms(n):
    """Keep both signs of the vertical index and count an axis point just once."""
    return [u * (-1 if ((u-1)//2 + v) % 2 else 1)
            for u, v in norm_pairs(n) for _ in range(2 if v else 1)]


def theta_examples(check):
    from count_points import count_points

    coefficients = eta_coefficients(997)
    check(421, [coefficients[n] for n in (9,13,17)] == [-3,6,2], "b₁₃=−2+8=6")
    even = [1]
    rest = [1]
    for j in range(1,5):
        factor = [1] + [0]*(j-1) + [-1]
        for _ in range(3 if j % 2 == 0 else 0):
            even = multiply(even, factor, 5)
        for _ in range(1 if j % 2 == 0 else 2):
            rest = multiply(rest, factor, 5)
    check(422, even == [1,0,-3,0,0] and rest == [1,-2,0,0,2]
          and multiply(even,rest,5) == coefficients[1:18:4], "1,−2,0,0,2")
    signed_squares = Counter()
    for v in range(-6,7):
        signed_squares[4*v*v] += 1 if v % 2 == 0 else -1
    check(423, [signed_squares[j] for j in (0,4,8,16,36,48,144)] == [1,-2,0,2,-2,0,2],
          "indices ±6 give +2 at 144")
    odd = [1]
    for j in range(1,16):
        for _ in range(3):
            odd = multiply(odd, [1]+[0]*(j-1)+[-1], 16)
    check(424, [odd[k] for k in (0,1,3,6,10,15)] == [1,-3,5,-7,9,-11]
          and sum(v != 0 for v in odd) == 6, "u=11 and j=5 give −11")
    check(425, [theta_terms(n) for n in (13,17,29,37)] ==
          [[3,3],[1,1],[-5,-5],[-1,-1]], "b₂₉=−10 and b₃₇=−2")
    check(426, theta_terms(85) == [7,7,-9,-9] and coefficients[85] == -4,
          "b₈₅=−4")
    primes = prime_list(997)
    split = [p for p in primes if p % 4 == 1]
    check(427, all(len(theta_terms(p)) == 2 and theta_terms(p)[0] % 4 == (p+1)//2 % 4
                   for p in split) and (ap(73),ap(109)) == (-6,6), "traces are −6 and 6")
    # Three independent calculations. The proofs in the lessons explain the full family.
    check(428, len(primes) == 167 and len(split) == 80 and all(
        p+1-count_points(p) == coefficients[p] == sum(theta_terms(p)) for p in primes)
        and coefficients[113] == -14, "1+14T+113T²")
    check(429, theta_terms(25) == [-3,-3,5] and theta_terms(169) == [5,5,13]
          and all(sum(theta_terms(n)) == coefficients[n] for n in range(1,998))
          and counts(7,2) == 64, "49+1+14=64")
    check(430, (counts(61,1),ap(61),ap(101),counts(101,2)) == (72,-10,-2,10400)
          and sum(jacobi_terms(101,2)) == 1+10j, "10201+1+198=10400")


def hecke_transfer_examples(check):
    b = eta_coefficients(13**2 * 5**2)

    def output(p, n):
        return b[p*n] + (p*b[n//p] if n % p == 0 else 0)

    def phase_average(p, n):
        return sum(cmath.exp(2j*math.pi*n*j/p) for j in range(p))/p

    check(431, all(abs(phase_average(3,n)-int(n % 3 == 0)) < 1e-12 for n in (2,3,5,9))
          and [n//3 for n in (2,3,5,9) if n % 3 == 0] == [1,3], "−q+7q³")
    check(432, [output(5,n) for n in (1,5,13,25)] == [-2,4,-12,2] and output(7,7) == 0,
          "12+5(−2)=2")
    check(433, -4*output(17,1) == -8 and all(output(p,n) == b[p]*b[n]
          for p in (3,5,7,13,17) for n in range(1,100)), "seventeenth coefficient is −8")
    check(434, [b[5**r] for r in range(5)] == series(5,4)
          and series(17,3) == [1,2,-13,-60], "2(−13)−17·2=−60")
    check(435, all(b[m*n] == b[m]*b[n] for m in [1,5,25] for n in [1,13,169])
          and [b[n] for n in (85,425,75)] == [-4,-2,0], "b₄₂₅=(−1)·2=−2")

    def projective_lines(p):
        return {frozenset((x*k % p,y*k % p) for k in range(p))
                for x,y in product(range(p),repeat=2) if x or y}

    check(436, len(projective_lines(5)) == 6 and det([[1,0],[3,5]]) == 5
          and {(2*k % 5,k) for k in range(5)} == {(x,3*x % 5) for x in range(5)},
          "basis (1,3),(0,5)")

    # At the root all moves are outward. Else exactly one step can backtrack.
    layers = [{()}]
    for _ in range(3):
        children = {v+(j,) for v in layers[-1] for j in range(6 if not v else 5)}
        layers.append(children)
    check(437, list(map(len,layers)) == [1,6,30,150] and len(layers[0] | layers[2]) == 31,
          "30+1=31")
    check(438, 4*(3+3*1) == 24 and ap(5)**2-len(layers[1]) == -2 and b[25] == -1,
          "sphere sum is 4−6=−2")
    f1 = Q(ap(5),6)
    f2 = (ap(5)*f1-1)/5
    check(439, f1 == Q(-1,3) and f2 == Q(-1,15) and 30*f2 == -2
          and abs((1j/math.sqrt(7))**2 + 1/7) < 1e-12, "f₂=−1/15")
    check(440, Q(ap(13)**2-14,14*13) == Q(11,91) and
          (b[289],ap(17)**2-18,counts(17,2)) == (-13,-14,320), "289+1+30=320")

    alpha, beta = 3+2j, 3-2j
    check(441, (alpha+beta,alpha*beta) == (ap(13),13) and abs(1/alpha-beta/13) < 1e-12
          and evaluate([5,2,1],-1+2j) == 0, "1+2T+5T²")
    pair = [-1+2j,-1-2j]
    weights = [x*y for x in pair for y in pair]
    check(442, weights == [-3-4j,5,5,-3+4j] and sum(weights) == 4
          and b[169] == 23, "trace is 4=(−2)²")
    polynomial = [1]
    for w in weights:
        polynomial = multiply(polynomial,[1,-w])
    check(443, polynomial == [1,-4,-10,-100,625] and (alpha*beta)**4 == 28561,
          "1,−4,−10,−100,625")
    check(444, sum(Q(i,j) for i,j in product([2,3],repeat=2)) == Q(25,6)
          and abs(sum(x/y for x,y in product([alpha,beta],repeat=2))-36/13) < 1e-12,
          "36/13 and 23/13")
    jordan = [[2,3],[0,2]]
    candidates = [[[a,b],[c,d]] for a,b,c,d in product(range(3),repeat=4)]
    check(445, trace(mm(jordan,jordan)) == 8 and
          all((mm(jordan,m) == mm(m,jordan)) == (m[1][0] == 0 and m[0][0] == m[1][1])
              for m in candidates), "4I+12N")
    check(446, [v for v in product(range(-1,2),repeat=2) if (-v[0],v[1]) == v]
          == [(0,-1),(0,0),(0,1)] and multiply([1,-5],[1,5,25],3) == [1,0,0],
          "reciprocal starts 1,5,25")
    pairs = product([(1,2),(-1,3)],[(1,5),(-1,7)])
    check(447, [x*y for (a,x),(c,y) in pairs if a*c == 1] == [10,21]
          and 4*2 == 8, "(1−10T)(1−21T)")
    monodromy = [[0,1],[0,0]]
    frobenius = [[2,0],[0,6]]
    check(448, mm(monodromy,frobenius) == [[3*x for x in row] for row in mm(frobenius,monodromy)]
          and mm(monodromy,monodromy) == [[0,0],[0,0]], "2=6/3")
    # Columns of D in the basis 11, 12, 21, 22.
    action = [[0,1,1,0],[0,0,0,1],[0,0,0,1],[0,0,0,0]]
    check(449, all((not any(mv(action,v))) == (v[3] == 0 and v[1]+v[2] == 0)
                   for v in product(range(-2,3),repeat=4))
          and multiply([1,-4],[1,-12]) == [1,-16,48], "1−16T+48T²")
    check(450, multiply([1,-9],[1,-45]) == [1,-54,405]
          and sum(a*c for a,c in product([3,15],repeat=2)) == 324, "1−54T+405T²")


def square_table(p, c):
    """Count square roots of a + bu over F_p with u² = c, a nonsquare."""
    if pow(c, (p-1)//2, p) != p-1:
        raise ValueError(f"{c} does not define a quadratic extension at {p}")
    return Counter(((a*a+c*b*b) % p, 2*a*b % p) for a, b in product(range(p), repeat=2))


def analyze_pairs(p, c, d=1):
    """Enumerate y² = x³ − d²x over F_(p²), retaining one sign per conjugate pair."""
    squares = square_table(p, c)
    signs = Counter()
    n = 1  # infinity
    for a, b in product(range(p), repeat=2):
        xa, xb = (a*a+c*b*b) % p, 2*a*b % p
        size = squares[((xa*a+c*xb*b-d*d*a) % p, (xa*b+xb*a-d*d*b) % p)]
        n += size
        if 0 < b <= (p-1)//2:
            signs[size-1] += 1
    return signs[1], signs[-1], n


def global_sign_examples(check):
    s3 = square_table(3, 2)
    s5 = square_table(5, 2)
    check(451, [s3[x] for x in [(2,0),(0,1),(1,1),(1,2)]] == [2,2,0,0]
          and s5[(0,1)] == 0 and s5[(2,0)] == 2, "u¹²=−1")
    swap = [[0,1],[1,0]]
    check(452, mv(swap,[1,-1]) == [-1,1] and trace(swap) == 0
          and trace(mm(swap,swap)) == 2, "one orbit of length six")

    def returns(places, r):
        return sum(d*sign**(r//d) for d,sign in places if r%d == 0)

    orbit_signs = [(1,1),(1,-1)] + [(2,s3[(a,1)]-1) for a in range(3)]
    check(453, returns(orbit_signs,2) == 0 and
          [returns([(1,-1),(2,-1),(3,-1)],r) for r in (4,6)] == [3,2],
          "1−2+3=2")
    check(454, sum(s5.values()) == 25 and
          sum(s5[a,b]-1 for a in range(5) for b in (1,2)) == -2, "4+2S=0 from the return rule, so S=−2")
    check(455, columns(5) == [1,1,2,2,1] and columns(7) == [1,1,0,0,2,2,1],
          "N₁=8, S₁=0")
    check(456, multiply([1,-6,13],series(13,2),3) == [1,0,0]
          and counts(13,2) == 160, "23−36+13=0")
    alpha = -1+2j
    check(457, abs(2*(1/alpha**2).real + 6/25) < 1e-12
          and counts(5,2) == 32 and counts(7,2) == 64, "−6/25")
    check(458, 2*(alpha**3).real == 22 and (3+2j)**3 == -9+46j
          and counts(13,3) == 2216, "2197+1+18=2216")
    check(459, columns(7)[2:6] == [0,0,2,2] and columns(7,3)[2:6] == [2,2,0,0]
          and sum(columns(5,2))+1 == 4, "It becomes −2, giving 4 points")

    check(460, analyze_pairs(13,2) == (34,44,160)
          and analyze_pairs(17,3) == (72,64,320), "A=72, B=64")


def bundle_examples(check):
    def lines(q):
        return {(1,0)} | {(x,1) for x in range(q)}

    check(461, len(lines(3))*5 == 20 and len(lines(5))*(-2) == -12, "6·(−2)=−12")
    images = {(x % 5,y) for a in range(5) for x,y in [mv([[1,-a],[0,1]],[a,1])]}
    check(462, images == {(0,1)} and mv([[1,2],[0,1]],[3,1]) == [5,1], "3+2=0")

    def hecke(q, m, f):
        return sum(f[m+1 if not m or not y else m-1] for x,y in lines(q))

    check(463, [hecke(5,m,[4,-1,3,2]) for m in range(3)] == [-6,23,-3], "3+5·4=23")
    f = [1,Q(1,2),-2,Q(-11,2)]
    check(464, all(hecke(3,m,f) == 2*f[m] for m in range(3))
          and 5*Q(-1,5)+1 == 0, "−11/2+3/2=−4")

    def mul(z, w, p, c):
        a,b = z
        x,y = w
        return (a*x+c*b*y) % p,(a*y+b*x) % p

    def power(z, r, p, c):
        v = (1,0)
        for _ in range(r):
            v = mul(v,z,p,c)
        return v

    check(465, power((0,1),3,3,-1) == (0,2) and power((1,1),5,5,2) == (1,4),
          "(1+u)⁵=1−u")

    def closures(p, c):
        units = set(product(range(p),repeat=2))-{(0,0)}
        ratios = [power(u,p-1,p,c) for u in units]
        classes = {frozenset(mul(u,r,p,c) for r in ratios) for u in units}
        return len(classes), len(set(ratios)), ratios.count((1,0))

    check(466, closures(3,-1) == (2,4,2) and closures(5,2) == (4,6,4),
          "four classes and four stabilizing changes")
    perm = [[0,0,1],[1,0,0],[0,1,0]]
    adjacency = [[0,5,2],[2,0,5],[5,2,0]]
    check(467, trace(mm(mm(perm,perm),adjacency)) == 6 and trace(mm(perm,adjacency)) == 15,
          "three backward arrows, giving 15")
    check(468, [(ap(p),p*p+1-counts(p,2)) for p in (5,13)] == [(-2,-6),(6,10)]
          and (6**2+10)//2 == 23, "(36−10)/2=13")
    diag = [[1,0],[0,-1]]
    check(469, det(diag)**2 == 1 and mv(diag,[1,0]) == [1,0]
          and all(9**r > 1 for r in range(1,5)), "preserves two lines")
    check(470, hecke(5,2,[0,-2,0,7]) == -3 and power((2,1),5,5,2) == (2,4)
          and sum(power((0,b),5,5,2) != (0,b) for b in range(5)) == 4, "7+5(−2)=−3")


def adelic_examples(check):
    def order(n, p):
        result = 0
        while n % p == 0:
            n //= p
            result += 1
        return result

    def loss(factors, p, width=1, scale=1):
        weights = [p**(-order(d,p)*scale/width) for d in factors]
        return width * math.log(len(weights)/sum(weights))

    m = [[3,-2],[2,3]]
    check(471, det(m) == 13 and trace(m) == 6 and
          all(x % 13 == 0 for x in mv(m,[8,-1])) and
          all(x % 5 == 0 for x in mv([[-1,-2],[2,-1]],[-2,1])),
          "(−2,1) is a kernel vector")
    check(472, mm(mm([[1,-1],[-2,3]],m),[[1,5],[0,1]]) == [[1,0],[0,13]]
          and mm(mm([[1,0],[-2,1]],[[2,4],[4,14]]),[[1,-2],[0,1]]) == [[2,0],[0,6]],
          "diagonal entries 2 and 6")
    sheared = mm([[2,0],[0,6]],[[1,0],[1,1]])
    check(473, math.isclose(loss([2,6],2)+loss([2,6],3),math.log(3))
          and loss([1,169],13) > loss([1,13],13) and det(sheared) == 12
          and sum(x*x for row in sheared for x in row) == 76
          and 9 < 12 < 40, "totaling ln 3")
    check(474, math.isclose(loss([1,25],5,2),math.log(25/9))
          and [round(loss([1,9],3,w),3) for w in [1,2]] == [0.588,0.811],
          "ln(25/9)")
    check(475, all(math.isclose(loss([1,9],3,2*t,t),2*t*math.log(3/2))
                   for t in [1,3,6]), "12 ln(3/2)")
    c = (2+1j)**2*(2-1j)
    check(476, (2-2) % 5 == 0 and (2+2) % 5 != 0 and abs(c)**2 > 124
          and math.isclose(math.log(abs(c)),1.5*math.log(5)), "5√5")
    grid = [Q(t,24) for t in range(25)]
    check(477, [t for t in grid if max(4-3*t,3*t) <= 2] == [Q(2,3)]
          and not any(max(2*t,2-2*t) <= Q(3,4) for t in grid),
          "t=2/3 is forced")

    def elimination(rows):
        rows = [list(map(Q,row)) for row in rows]
        rank = 0
        for col in range(len(rows[0])):
            pivot = next((k for k in range(rank,len(rows)) if rows[k][col]),None)
            if pivot is None:
                continue
            rows[rank],rows[pivot] = rows[pivot],rows[rank]
            for j in range(rank+1,len(rows)):
                scale = rows[j][col]/rows[rank][col]
                rows[j] = [v-scale*w for v,w in zip(rows[j],rows[rank])]
            rank += 1
        return rank

    # Search binary measuring rows as a finite check on both examples. The
    # all-complex lower bound is proved by the block decomposition on the page.
    def minimum(q):
        ij = list(product(range(q),repeat=2))
        return min(elimination([[int(j == h)*x[q*i+k] for h,k in ij] for i,j in ij])
                   for x in product(range(2),repeat=q*q) if any(x))

    check(478, minimum(2) == 2 and minimum(3) == 3, "minimum nonzero rank three")
    check(479, all(Q(math.isqrt(n),2*math.isqrt(n)) == Q(1,2)
                   and math.isqrt(n)**2 <= n for n in range(1,1025)),
          "bₙ/qₙ=1/2")
    check(480, det([[-3,-6],[6,-3]]) == 45 and 2*(9+36) == 90
          and math.isclose(loss([3,15],3)+loss([3,15],5),math.log(5))
          and Q(3,2)*2-Q(295,100) == Q(1,20), "losses are ln 3 and ln(5/3)")


def source_reading_examples(check):
    # Offline logical and numerical exercises. The optional check_gln_sources.py
    # checks the actual pin and target declarations independently.
    check(481, 3858-29 == 3829, "3858−29=3829")

    def leaf(tree, path):
        for index in path:
            tree = tree[int(index)-1]
        return tree

    before = (("A",("B","C")),("D","E"))
    after = ("A",(("B","C"),("D","E")))
    check(482, [leaf(before,p) for p in ("11","121","122","21","22")] == list("ABCDE")
          and [leaf(after,p) for p in ("211","212","221")] == list("BCD"), ".2.2.1 for D")

    tests = list(product([False,True],repeat=2))
    implication = lambda d,c: all(not u or v for u,v in zip(d,c))
    check(483, all(not (implication(d,c) and any(d)) or any(c)
                   for d,c in product(tests,repeat=2))
          and implication(tests[0],tests[0]) and not any(tests[0]), "both existence claims fail")

    # Fix a geometric semisimple representation. Exhaust two possible families,
    # each with I, M, algebraicity and a cuspidal representative as separate bits.
    families = list(product([False,True],repeat=4))
    models = set()
    for irreducible, x, y in product([False,True],families,families):
        witnesses = [(a,c) for i,m,a,c in (x,y) if i and m]
        automorphic = bool(witnesses)
        cuspidal = all(a and (irreducible == c) for a,c in witnesses)
        conclusion = any(a and (not irreducible or c) for a,c in witnesses)
        models.add((automorphic,cuspidal,irreducible,conclusion))
    weights = [(u+Q(1,2)).denominator == 1 for u in (Q(1,2),0)]
    check(484, weights == [True,False]
          and all((True,True,r,True) in models and (True,True,r,False) not in models
                  and (True,False,r,False) in models and (False,True,r,False) in models
                  for r in (False,True)), "the cuspidal field")
    check(485, ({2,5} | {3,5}) == {2,3,5} and ({2,7} | {7,11,13}) == {2,7,11,13},
          "combined exception list is {2,7,11,13}")
    inverses = [Q(1,d) for d in (3,3,1)]
    check(486, sum(inverses) == Q(5,3) and math.prod(inverses) == Q(1,9)
          and multiply([1,Q(-1,2)],[1,Q(-1,5)]) == [1,Q(-7,10),Q(1,10)], "5/3 and product 1/9")
    obligations = {"continuous","ramified","IsDeRham"}
    check(487, obligations-{"continuous","ramified","semisimple"} == {"IsDeRham"},
          "missing evidence is IsDeRham")
    t, inv = [[3,0],[0,1]], [[Q(1,3),0],[0,1]]
    check(488, all(mm(mm(t,[[1,2*n],[0,1]]),inv) == [[1,6*n],[0,1]]
                   for n in range(-6,7)), "T=diag(3,1)")
    # Exit statuses transcribed from the dated report. Exit 2 here was a
    # declined export in each con-ron run. This does not invoke any checker.
    statuses = {"challenge export":0, "comparator":0, "con-leche --compare":0,
                "con-ron --compare":2, "Lean paranoid":0, "nanoda":0,
                "con-leche":0, "con-ron":2}
    declined = {name for name,status in statuses.items() if status == 2}
    check(489, Counter(statuses.values()) == {0:6,2:2}
          and declined == {"con-ron --compare","con-ron"}, "8=6+2+0")
    check(490, Counter(Q(1,n) for n in (2,2,3)) == {Q(1,2):2,Q(1,3):1}
          and ({3,7} | {2,7}) == {2,3,7}, "{1/2,1/2,1/3}")


def twisted_family_examples(check):
    def sign(n, p):
        if n % p == 0:
            return 0
        return 1 if pow(n,(p-1)//2,p) == 1 else -1

    def twisted_count(d, p):
        fibers = Counter(y*y % p for y in range(p))
        return 1 + sum(fibers[(x**3-d*d*x) % p] for x in range(p))

    b = eta_coefficients(350)
    primes = prime_list(313)
    check(491, [twisted_count(d,p) for d,p in [(2,5),(2,13),(3,13)]] == [4,20,8],
          "trace −6 and count 20")
    check(492, (1+2j)**3+(1-2j)**3 == -22 and -series(5,3)[3] == -12
          and counts(13,2) == 160, "2(−1)−5·2=−12")
    check(493, all(any(pow(z,3,p) == 1 for z in range(2,p)) == (sign(-3,p) == 1)
                   for p in primes if p > 3) and 5**2 % 7 == 4, "both square to 4")
    z = cmath.exp(2j*math.pi/3)
    check(494, all(abs((z**n-z**(-n))/(z-z**2)-sign(n,3)) < 1e-11 for n in range(1,300))
          and [b[n]*sign(n,3) for n in (25,29,45)] == [-1,10,0], "−q²⁵+10q²⁹")
    c = [v*sign(n,3) for n,v in enumerate(b)]
    check(495, all(c[p*n]+(p*c[n//p] if n%p == 0 else 0) == c[p]*c[n]
                   for p in primes if p>3 for n in range(1,350//p+1))
          and c[289] == -13, "c₂₈₉=−13")

    def gauss(ell, p, root):
        return sum(sign(x,ell)*pow(root,x,p) for x in range(1,ell)) % p

    check(496, gauss(5,11,3) == 4 and gauss(7,29,16) == 15 and 15**2 % 29 == 22,
          "225≡22=−7")
    check(497, all(sign(sign(-1,ell)*ell,p) == sign(p,ell)
                   for p,ell in permutations(primes,2)) and sign(7,11) == -1, "χ₁₁(7)=−1")

    def multiplier(ell, n):
        z = cmath.exp(2j*math.pi/ell)
        sums = [sum(sign(a,ell)*z**(a*r) for a in range(1,ell)) for r in [n,1]]
        return sums[0]/sums[1]

    check(498, all(abs(multiplier(ell,n)-sign(n,ell)) < 1e-11
                   for ell in (3,5,7,11,13) for n in range(1,30))
          and [c[n]*sign(n,5) for n in (13,17,25)] == [-6,2,0], "d=−15")
    gamma = [[3,1],[800,267]]
    delta = mm(mm([[1,Q(1,5)],[0,1]],gamma),[[1,Q(-4,5)],[0,1]])
    first = mm(mm([[1,Q(1,3)],[0,1]],[[1,0],[288,1]]),[[1,Q(-1,3)],[0,1]])
    check(499, first == [[97,-32],[288,-95]] and det(first) == 1
          and delta == [[163,-76],[800,-373]] and det(delta) == 1
          and delta[1][0]%32 == 0 and sign(1,5) == sign(4,5), "−60799+60800=1")

    # Compare two independent computations, direct cubic fibers and a filtered
    # eta expansion, for every positive odd squarefree m below 100.
    for m in range(1,100,2):
        factors = [ell for ell in primes if m%ell == 0]
        if math.prod(factors) != m:
            continue
        d = math.prod(sign(-1,ell)*ell for ell in factors)
        for p in primes:
            if m%p == 0:
                continue
            trace = p+1-twisted_count(d,p)
            filtered = b[p]*math.prod(sign(p,ell) for ell in factors)
            if trace != filtered:
                raise ValueError(f"Twisted comparison at m={m}, p={p}: {trace} != {filtered}")
    # Independently count over both extension fields used in the workshop and key.
    check(500, twisted_count(-15,73) == 68 and twisted_count(-35,181) == 164
          and twisted_count(-35,43) == 44 and twisted_count(21,61) == 52
          and analyze_pairs(61,2,21)[2] == 61**2+1-(10**2-122) == 3744
          and analyze_pairs(181,2,-35)[2] == 181**2+1-(18**2-362) == 32800,
          "32761+1+38=32800")


def twist_fiber(m, p):
    """Count on this integral equation, including infinity. Inspect the affine singular locus."""
    points = [(x, y) for x, y in product(range(p), repeat=2)
              if (y*y-x**3+m*m*x) % p == 0]
    singular = [(x, y) for x, y in points if (3*x*x-m*m) % p == (2*y) % p == 0]
    return len(points)+1, singular


def vp_integer(n, p):
    if not n:
        raise ValueError("Expected a nonzero integer")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def exceptional_examples(check):
    check(501, twist_fiber(5, 5) == (6, [(0, 0)]) and twist_fiber(5, 7) == (8, [])
          and twist_fiber(7, 11) == (12, []), "quadratic is 1+11T²")
    p = 13
    cusp = {(x, y) for x, y in product(range(p), repeat=2) if (y*y-x**3) % p == 0}
    check(502, cusp == {(t*t % p, t**3 % p) for t in range(p)}
          and 8*pow(12, -1, p) % p == 5 and analyze_pairs(13, 2, 0)[2] == 170,
          "169+1=170")
    check(503, [x for x in range(11) if x*x % 11 == 3] == [5, 6] and pow(7, 5, 11) == 10
          and square_signs(5)[2] == -1 and square_signs(7)[2] == 1, "7⁵=10")
    for p in prime_list(31):
        for a in range(1, p):
            pts = {(x, y) for x, y in product(range(p), repeat=2) if (y*y-x*x*(x+a)) % p == 0}
            parametrized = {((t*t-a) % p, t*(t*t-a) % p) for t in range(p)}
            if pts != parametrized | {(0, 0)} or len(pts) != p - square_signs(p)[a]:
                raise ValueError(f"Check slopes at p={p}, a={a}")
    check(504, [11**r+1-(-1)**r for r in (1, 2, 3)] == [13, 121, 1333], "13,121,1333")
    check(505, analyze_pairs(7, 3, 5)[2] == 64 and counts(11, 4) == 14400
          and series(11, 4)[4] == 121 and 11**4 == 14641, "14642−242=14400")
    check(506, twist_fiber(3, 5) == (4, []) and twist_fiber(75, 5) == (6, [(0, 0)])
          and twist_fiber(75, 7) == twist_fiber(3, 7), "−9·625=−5625")
    check(507, [vp_integer(64*m**6, 7) for m in (7, 7**3)] == [6, 18]
          and 7**6 // 7**4 == 49, "exponents are 6 and 18")
    check(508, vp_integer(64*45**6, 3) == 12 and twist_fiber(45, 3) == (4, [(0, 0)])
          and twist_fiber(5, 3) == (4, []), "the nonminimal cusp also has four points")
    # F4 in the basis 1,u, with u² = u+1. The two bits are the two coefficients.
    def mul4(x, y):
        a, b, c, d = x & 1, x >> 1, y & 1, y >> 1
        return (a*c ^ b*d) + 2*(a*d ^ b*c ^ b*d)

    f4 = {(x, y) for x, y in product(range(4), repeat=2)
          if mul4(y, y) == mul4(mul4(x, x), x) ^ x}
    check(509, f4 == {(0, 0), (1, 0), (2, 2), (3, 3)} and mul4(2, 2) == 3
          and twist_fiber(5, 2) == (3, [(1, 0)]), "Squaring gives (u+1,u+1)")
    check(510, [twist_fiber(15, p)[0] for p in (2, 3, 5, 7, 13)] == [3, 4, 6, 8, 20]
          and 6**2-13 == 23 and analyze_pairs(5, 2, 15)[2] == 26, "36−13=23")


def unit_conductor(m, chi):
    """Find the smallest divisor that retains the values on units."""
    units = [a for a in range(m) if math.gcd(a, m) == 1]
    for d in range(1, m+1):
        if m % d == 0 and len({(a % d, chi(a)) for a in units}) == len({a % d for a in units}):
            return d


def character_product(modulus, a):
    return math.prod(square_signs(p)[a % p] for p in prime_list(modulus) if modulus % p == 0)


def conductor_examples(check):
    check(511, 42**6 == 14112*388962 and 32*21**2 == 14112, "2·21⁴=388962")
    check(512, [vp_integer(594, p) for p in (2, 3, 11)] == [1, 3, 1]
          and vp_integer(800, 2)-2 == 3, "594/22=27")
    check(513, all(vp_integer(-16*p**k*(4+27*p**k),p) == k
                   for p in [5,7] for k in range(1,12)), "discriminant exponent is 9")
    check(514, [11**3+1-square_signs(11)[a]**3 for a in (3, 7)] == [1331, 1333]
          and all(vp_integer(-16*5*(4*a**3+135),5)==1 for a in [1,2]), "N₃=1333")

    def record(c, d):
        # y²+y=x³−x²+cx+d
        b2, b4, b6, b8 = -4, 2*c, 1+4*d, -4*d-1-c*c
        disc = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
        pts = [(x,y) for x,y in product(range(11),repeat=2)
               if (y*y+y-x**3+x*x-c*x-d)%11 == 0]
        return disc, len(pts)+1, [(x,y) for x,y in pts if (3*x*x-2*x+c)%11 == (2*y+1)%11 == 0]

    check(515, record(-10,-20) == (-161051,11,[(5,5)]) and record(0,0) == (-11,11,[(8,5)]),
          "minimal exponents 1 and 5")
    check(516, unit_conductor(21, lambda x:square_signs(7)[x%7]) == 7
          and unit_conductor(15, lambda x:square_signs(5)[x%5]) == 5,
          "The conductor is seven")
    def cyclic_test(m, order):
        values = {pow(2,j,m):j%order for j in range(20 if m == 25 else 6)}
        return unit_conductor(m, values.__getitem__)
    check(517, [cyclic_test(m,n) for m,n in [(25,2),(25,5),(9,3),(9,2)]] == [5,25,9,3],
          "conductors are 9 and 3")
    check(518, [character_product(35,x) for x in (31,22)] == [-1,-1]
          and all(unit_conductor(m,lambda x:character_product(m,x)) == m
                  for m in range(1,100,2) if all(m%(p*p) for p in prime_list(m))),
          "Both signs equal −1")
    check(519, math.lcm(96,160) == 480 and 288%32 == 0 and 96%160 and 160%96, "Γ₀(480)")
    check(520, [character_product(33,x) for x in [13,23]] == [-1,-1]
          and [vp_integer(34848,p) for p in (2,3,11)] == [5,2,2]
          and 32*35**2 == 39200, "32·1089=34848")


def local_field_examples(check):
    def v(x,p):
        return vp_integer(x.numerator,p)-vp_integer(x.denominator,p)

    points = [Q(i,9) for i in (2,29,5)]
    check(521, [v(x,3) for x in points] == [-2]*3
          and [v(points[j]-points[i],3) for i,j in ((0,1),(0,2),(1,2))] == [1,-1,-1],
          "common depth is −1")
    branch = [2*sum(5**i for i in range(k)) for k in range(1,9)]
    check(522, branch[:4] == [2,12,62,312] and all(v(Q(x)+Q(1,2),5)==k
          for k,x in enumerate(branch,1)), "2,12,62,312")
    sums = [sum((-14)**i for i in range(k)) for k in range(1,9)]
    check(523, sums[2] == 183 and all(v(x-Q(1,15),p)==k
          for k,x in enumerate(sums,1) for p in (2,7)), "2745=1+2744")
    def newton(x):
        return x-(x*x+1)/(2*x)

    check(524, newton(newton(Q(5))) == Q(119,120) and 239**2+1==2*13**4
          and newton(newton(Q(2))) == Q(-7,24) and 182**2+1==53*5**4, "33125=53·625")
    for n in range(3,12):
        if {r*r % (2**n) for r in range(1,2**n,2)} != set(range(1,2**n,8)):
            raise ValueError(f"Odd squares at depth {n}")
    check(525, all((x*x+7)%2**n==0 for n,x in enumerate([1,5,5,21],3))
          and 41**2-17 == 13*128, "441+7=448=7·64")
    # The norm of a+bπ is a²−π²b². Check its valuation by direct cancellation.
    check(526, all(vp_integer(a*a-d*b*b,p) == min(2*vp_integer(a,p),1+2*vp_integer(b,p))
          for p,d in ((5,5),(7,21)) for a,b in product(range(1,51),repeat=2))
          and vp_integer(49**2-21*14**2,7) == 3, "giving 3. The inverse has value −1")
    check(527, all((u*u-u-3)%2 for u in (0,1)) and 1+4*3 == 13, "θ²−θ−3=0")
    check(528, [((1-d)//4)%2 for d in [-15,21,33,-35]] == [0,1,0,1]
          and (1-21)//4 == -5 and (1+35)//4 == 9, "−5 and 9")
    check(529, [square_signs(p)[-15%p] for p in (3,5,7,17)] == [0,0,-1,1]
          and 74**2+15 == 19*289, "5491=19·289")
    check(530, (-35)%8 == 5 and [square_signs(p)[-35%p] for p in (3,5,7,19)] == [1,0,0,-1],
          "X²−X+9")


def inertia_examples(check):
    lifts = [(i,j) for i,j in product(range(125),repeat=2) if (i%25,j%25)==(13,9)]
    check(531, (88,84) in lifts and len(lifts)==25 and (41%27,75%27)==(14,21),
          "5·5=25 continuations")
    def frob_data(p):
        n, singular = twist_fiber(1,p)
        if singular:
            raise ValueError(f"Expected good reduction at {p}")
        a = p+1-n
        return a, Q(a,p)

    check(532, [frob_data(p) for p in (5,13)]==[(-2,Q(-2,5)),(6,Q(6,13))],
          "arithmetic trace is 6/13")
    # The second coordinate is y/(d sqrt(d)). Compare squares over Q.
    check(533, all(Q(y*y,d**3)==Q(x,d)**3-Q(x,d)
                   for d,x,y in [(5,-4,6),(-7,25,120)]), "25³−49·25=14400=120²")
    box = list(product(range(-2,3), repeat=2))
    fixed = [{v for v in box if action(*v)==v}
             for action in (lambda x,y:(x+3*y,y), lambda x,y:(x,2*x+y))]
    check(534, [len(a) for a in fixed]==[5,5] and fixed[0]&fixed[1]=={(0,0)},
          "first equation forces y=0")
    perms = list(permutations(range(3)))
    rotations = [t for t in perms if t[1]==(t[0]+1)%3]
    def cost(groups, dim):
        # Average the character of the permutation module, removing its
        # constant summand when dim is two.
        total = 0
        for group in groups:
            trace_sum = sum(sum(i==j for i,j in enumerate(t))-(3-dim) for t in group)
            total += Q(len(group)*dim-trace_sum,len(groups[0]))
        return total

    check(535, cost([perms,rotations],2)==3 and cost([rotations]*3,3)==6,
          "Swan sum is 2+2=4")
    check(536, all(math.gcd(p**r,2)==1 for p in (3,11) for r in range(1,10))
          and [twist_fiber(33,p)[0] for p in [3,5,11]]==[4,4,12],
          "Both exponents are two")
    check(537, [(-m)%8 for m in (11,15)]==[5,1]
          and all(vp_integer(32*m*m,2)==5 for m in range(1,101,2)),
          "−11≡5, giving value −1")
    residues = [(x**3-25*x)%13 for x in range(13)]
    check(538, [residues[x] for x in (2,3,4,6,7,9,10,11)]==[10,4,3,1,12,10,9,3]
          and twist_fiber(5,13)==(20,[]) and twist_fiber(3,17)==(20,[]),
          "10,4,3,1,12,10,9,3")
    check(539, 13*65==13**2*5 and twist_fiber(5,13)==(20,[])
          and all((5*5)%p==0 or twist_fiber(25,p)==twist_fiber(1,p)
                  for p in prime_list(59)), "13·65=13²·5")
    check(540, 1485==9*3*5*11 and 32*1485**2==81*871200
          and 2**5*3**2*5**2*7**2==352800, "32·27225=871200")


def filtered_theta(m, n):
    if n%2==0 or math.gcd(n,m)>1:
        return 0
    return character_product(m,n)*sum(theta_terms(n))


def series_examples(check):
    def coeffs(m, indices):
        return [filtered_theta(m,n) for n in indices]

    check(541, coeffs(21,[11*i for i in range(1,12)])==[0]*10+[-11]
          and coeffs(5,[2,4,5,25,7,49])==[0,0,0,0,0,-7], "first term −11q¹¹")
    check(542, coeffs(5,[13**i for i in range(4)])==[1,-6,23,-60]
          and analyze_pairs(13,2,5)[2]==160
          and ((-3+2j)**3).real*2==18, "difference −78")
    check(543, coeffs(7,[5*13**i for i in range(4)])==[2,-12,46,-120]
          and coeffs(3,[13*5**i for i in range(4)])==[6,12,-6,-72],
          "72−26=46")
    check(544, coeffs(3,[15925,17])==[42,-2]
          and coeffs(5,[8281,5*8281,7*8281])==[-161,0,0],"15925=25·49·13")
    def divisor_count(n):
        return sum(n%i==0 for i in range(1,n+1))

    check(545, divisor_count(8281)*math.isqrt(8281)==819 and 2*8281==16562
          and all(filtered_theta(7,n)**2<=n*divisor_count(n)**2 for n in range(1,401)),
          "first bound is 819")
    def integral_bound(sigma):
        return (1+1/(sigma-Q(3,2)))**2

    check(546, [integral_bound(x) for x in (Q(5,2),2,Q(7,4),Q(8,5))]==[4,9,25,121]
          and sum(Q(divisor_count(n),n*n) for n in range(1,13))==
          sum(Q(1,(a*b)**2) for a,b in product(range(1,13),repeat=2) if a*b<=12),
          "1+10)²=121")
    check(547, Q(4,400)==Q(1,100)<Q(4,399) and 400**2<2**18==262144
          and math.gcd(math.factorial(100), math.factorial(100)+1)==1,
          "Y=160000")
    check(548, 3-2*Q(5,7)**2==Q(97,49) and Q(1,2)**2==4*Q(1,4)**2
          and next(i for i in range(1,10) if Q(4,2**i)<=Q(1,16))==6,
          "first attained at x=6")
    eta = eta_coefficients(32)
    check(549, [eta[n]+(2*eta[n//3] if n%3==0 else 0) for n in [1,3,5,15]]==[1,2,-2,-4]
          and eta[10]+3*eta[5]==-6, "second 1,2,−2,−4")
    check(550, 32*33**2==34848 and divisor_count(79625)==24
          and coeffs(33,[79625,11*79625])==[-504,0]
          and coeffs(15,[91,8281,24843])==[0,-161,0], "(−12)(−7)(−6)=−504")


def local_fraction(q, p):
    d = p**vp_integer(q.denominator, p)
    if d==1:
        return Q(0)
    return Q((q.numerator*pow(q.denominator//d,-1,d))%d,d)


def adelic_measure_examples(check):
    def v(q,p):
        return vp_integer(q.numerator,p)-vp_integer(q.denominator,p)

    primes = [2]+prime_list(43)
    check(551, all(v(Q(1,p),p)==-1 and v(Q(p),p)==1
                   and v(Q(p-1,p),p)==-1 for p in primes),
          "valuation at the moving prime is −1")
    check(552, [v(Q(14,9),p) for p in (2,3,7)]==[1,-2,1]
          and all(v(Q(p-1),p)==0 for p in primes), "valuations 1,−2,1")
    check(553, Q(-7,25)*(-10)==Q(14,5) and
          all(abs(q)*math.prod(Q(p)**-v(q,p) for p in primes)==1
              for q in [Q(14,9),Q(-7,25),Q(-4,3),Q(77,169)]),
          "rational unit at every prime")
    for n,d in product(range(-19,20),range(1,22)):
        q = Q(n,d)
        if (sum(local_fraction(q,p) for p in primes)-q).denominator!=1:
            raise ValueError(f"Global phase mismatch at {q}")
    check(554, [local_fraction(Q(-5,18),p) for p in (2,3)]==[Q(1,2),Q(2,9)]
          and Q(1,2)+Q(2,9)+Q(5,18)==1,"sum 13/18")
    def reduce_tuple(real, finite):
        r = sum(local_fraction(x,p) for p,x in finite.items())
        q = r+math.floor(real-r)
        if not all(local_fraction(finite.get(p,0)-q,p)==0 for p in primes):
            raise ValueError(f"Missing local correction for {q}")
        return q,real-q

    check(555, reduce_tuple(Q(13,6), {2:Q(3,4),5:Q(2,5)})==(Q(43,20),Q(1,60))
          and reduce_tuple(Q(-7,10), {3:Q(4,9),7:Q(3,7)})==(Q(-71,63),Q(269,630)),
          "final real coordinate is 269/630")
    check(556, [local_fraction(Q(11,20),p) for p in (2,5)]==[Q(3,4),Q(4,5)]
          and (Q(3,4)-Q(11,20))%1==Q(1,5), "turn 3/4−11/20=1/5")
    check(557, [local_fraction(Q(45,3**k),3) for k in range(4)]==[0,0,0,Q(2,3)]
          and [local_fraction(Q(4,k),2) for k in (1,2,4,3,9,8)]==[0]*5+[Q(1,2)],
          "test at 1/8 produces 1/2")
    check(558, Q(5)**-v(Q(2,125),5)/25==5
          and all(v(Q(2*(3+25*j),125),5)==-3 for j in range(125)),
          "mass starts at 1/25 and becomes 125/25=5")
    def phase(t):
        return cmath.exp(2j*math.pi*float(t))

    def ball_proxy(p,a,k,y):
        # Average over enough residues of the translated ball for this y.
        length = p**max(0,-v(y,p)-k)
        return sum(phase(local_fraction((a+p**k*j)*y,p)) for j in range(length))/(length*p**k)

    check(559, all(abs(ball_proxy(5,a,1,y)-result)<1e-12 for a in [3,8]
                   for y,result in [(Q(2,5),phase(Q(1,5))/5),(Q(1,25),0),(Q(10),0.2)]),
          "e(6/5)/5=e(1/5)/5")
    check(560, [n for n in range(-19,20) if (n+1)%12==0]==[-13,-1,11]
          and all(abs(math.prod(ball_proxy(p,-1,v(12,p),y) for p in (2,3))-expected)<1e-12
                  for y,expected in [(Q(5,12),phase(Q(7,12))/12),(Q(1,8),0)]),
          "e(−5/12)/12=e(7/12)/12")


def zeta_integral_examples(check):
    def measure(p,k):
        return Q(p)**-k * (1-Q(1,p))

    check(561, sum(measure(3,k) for k in range(-2,2))==Q(80,9)
          and all(measure(5,k)*Q(5)**k/(1-Q(1,5))==1 for k in range(-9,10)),
          "9−1/9=80/9")
    def geometric(p,h,s):
        return Q(p)**(-h*s)/(1-Q(p)**-s)

    check(562, geometric(3,2,2)==Q(1,72)
          and [geometric(5,h,1) for h in (-1,0,1)]==[Q(25,4),Q(5,4),Q(1,4)],
          "25/4−5/4=5")
    def shell(p,k,inverse):
        signs = [(-1)**k*x for x in square_signs(p)[1:]]
        return sum(Q(c**(1-int(inverse)),p-1) for c in signs)*Q(p)**(-2*k)

    check(563, [shell(3,k,inv) for k,inv in [(0,False),(0,True),(1,True)]]==[0,1,Q(1,9)]
          and shell(5,0,False)==0 and shell(5,0,True)==1, "answers are 0,1,1/9")
    check(564, [n for n in range(1,100) if vp_integer(n,2)==1 and vp_integer(n,3)>=2]
          ==[18,54,90] and (1-Q(1,4))*Q(1,18)**2==Q(1,432), "(1/324)(3/4)=1/432")
    # Direct quadrature is a numerical consistency check of the normalization.
    step = 1/400
    ft = sum(3*cmath.exp(-9*math.pi*(j*step-2)**2-2j*math.pi*j*step/4)
             for j in range(1601))*step
    check(565, abs(ft+math.exp(-math.pi/144))<1e-12,"−exp(−π/144)")

    def progression(a,m,t):
        return math.fsum(math.exp(-math.pi*t*(a+j*m)**2) for j in range(-80,81))

    check(566, abs(progression(2,6,1/36)-0.9567825944)<1e-11
          and abs(progression(1,4,1/16)-0.9999930253)<2e-11,
          "0.9999930253")
    r = Q(1,23**9)
    h = Q(1,250000)
    check(567, sum(Q(314,100)**j/math.factorial(j) for j in range(11))>23
          and 6*r/(1-r**3)<Q(4,10**12) and 4*h**4/(1-h**5)<Q(11,10**22)
          and abs(progression(0,1,1/9)-3)<4e-12,
          "below 1.1·10⁻²¹")
    integral = 2*step*math.fsum((j*step)**3*math.exp(-4*math.pi*(j*step)**2)
                               for j in range(2001))
    check(568, abs(integral-1/(16*math.pi**2))<1e-11, "1/(16π²)")
    correction = lambda s: Q(1,s-1)-Q(1,s)
    check(569, correction(3)==correction(-2)==Q(1,6)
          and all(correction(s)*s*(s-1)==1 for s in range(-50,51) if s not in (0,1)),
          "Both corrections are 1/6")
    def dual_ratio(p,k,w):
        return Q(p)**-k*geometric(p,-k,w)/geometric(p,0,w)

    check(570, dual_ratio(2,2,-2)*dual_ratio(3,1,-2)==Q(1,1728)
          and dual_ratio(2,1,-1)*dual_ratio(3,1,-1)==Q(1,36), "12⁻³=1/1728")


def axis_base(t, terms=110):
    """Truncated product for the example on the positive imaginary axis."""
    q = math.exp(-2*math.pi*t/math.sqrt(32))
    return q*math.prod((1-q**(4*j))**2*(1-q**(8*j))**2
                       for j in range(1,terms+1))


def completion_examples(check):
    coeffs = eta_coefficients(17)
    check(571, Q(coeffs[5],(2*5)**2)==Q(-1,50) and Q(coeffs[13],13**3)==Q(6,2197)
          and coeffs[13]*math.factorial(3)==36, "6/13³=6/2197")
    check(572, 288*Q(1,12)*Q(1,24)==1 and 288**2==82944==81*32**2
          and 800*Q(1,20)*Q(1,40)==1,"288²=82944")
    w = [[0,-1],[32,0]]
    u = [[1,1],[0,1]]
    check(573, mm(w,w)==[[-32,0],[0,-32]] and mm(w,u)==[[0,-1],[32,32]]
          and 32/(32j+32)**2==-1j/64, "1/(32·2i)=−i/64")
    check(574, Q(6,5)/(4*Q(-3,10))==-1
          and math.isclose(axis_base(1/3)/axis_base(3),9,abs_tol=1e-10),
          "4g(2)=−6/5")
    check(575, Q(3+12,12)==Q(5,4) and (-12j)*(-3j)==-36
          and all(math.isclose(axis_base(1/t),t*t*axis_base(t),rel_tol=1e-11)
                  for t in (1,2,3,4,5,7,9)), "leading exponent is (3+12)/12=5/4")
    check(576, sum(Q(2*n,4**n) for n in range(1,16))<Q(8,9)==2*Q(1,4)/Q(3,4)**2
          and all(axis_base(t)<=2*math.exp(-2*math.pi*t/math.sqrt(32))/
                  (1-math.exp(-2*math.pi/math.sqrt(32)))**2 for t in range(1,20)),
          "150 exp(−10)")
    # Integrate directly in the log coordinate on a symmetric finite mesh.
    mesh = [(j/100,axis_base(math.exp(j/100))) for j in range(-240,241)]
    def sample(s):
        return math.fsum(g*math.exp(s*x) for x,g in mesh)/100

    check(577, abs(sample(-1)-sample(3))<1e-11 and sample(3)>0,
          "completed value at −1 equals the completed value at three")
    s = 7/4+3j
    check(578, 1-(s-.5)==2-s-.5==-.25-3j
          and abs(abs((-3+2j)/math.sqrt(13))-1)<1e-14,
          "−1/4−3i")
    moment = math.fsum(x*g*math.exp(x) for x,g in mesh)
    check(579, abs(moment)<1e-10 and sample(1)>0 and
          max(abs(t*axis_base(t)-.21684530223565662) for t in [.5,2])<1e-12,
          "first derivative integrates u h(u)")
    # The odd axis model has g(1/t) = -t²g(t) regardless of modularity.
    def odd_moment(s):
        return math.fsum(x*math.exp((s-1)*x-x*x) for x,_ in mesh)

    check(580, odd_moment(1)==0 and abs(odd_moment(3)+odd_moment(-1))<1e-10
          and abs(odd_moment(3))>1 and abs(sample(1)*math.pi*2/math.sqrt(32)-.6555)<.0001,
          "at shifted u=1/2")


def scaled_curve_sum(m, t, k):
    rate = 2*math.pi*t/math.sqrt(32*m*m)
    return math.fsum(filtered_theta(m,n)*math.exp(-rate*n) for n in range(1,k+1))


def reflection_examples(check):
    def sign(m,n):
        return character_product(m,n)

    def fourier(m,n):
        return sum(sign(m,a)*cmath.exp(2j*math.pi*a*n/m) for a in range(m))

    for m in [3,5,7,11,15,21,33,35]:
        g = fourier(m,1)
        if any(abs(fourier(m,n)-sign(m,n)*g)>1e-10 for n in range(m)):
            raise ValueError(f"Unexpected character transform at {m}")
    check(581, abs(fourier(21,6))<1e-12 and sign(21,8)==sign(21,11)==-1
          and [a for a in range(1,15) if sign(15,a)==1]==[1,2,4,8], "8·6−6=42")
    check(582, abs(fourier(35,1)**2+35)<1e-10
          and abs(sum(abs(fourier(35,k))**2 for k in range(35))-840)<1e-9,
          "35·24=840")
    eta = eta_coefficients(65)
    check(583, [round((eta[k]*fourier(21,k)/fourier(21,1)).real) for k in (5,25,49,65)]
          ==[-2,-1,0,12], "−2,−1,0,12")

    def partner_map(m):
        return {a:-pow(32*a,-1,m)%m for a in range(1,m) if math.gcd(a,m)==1}

    check(584, [partner_map(15)[k] for k in (1,2,4,8)]==[7,11,13,14]
          and partner_map(5)=={1:2,2:1,3:4,4:3}, "2↔11")
    def shift(x):
        return [[1,x],[0,1]]

    for m in range(3,60,2):
        partners = partner_map(m)
        for a,b in partners.items():
            gamma = [[(1+32*a*b)//m,a],[32*b,m]]
            left = mm(shift(Q(a,m)),[[0,-1],[32*m*m,0]])
            right = mm(mm(gamma,[[0,-1],[32,0]]),shift(Q(b,m)))
            if partners[b]!=a or left!=[[v*m for v in row] for row in right]:
                raise ValueError(f"Translation mismatch at {m} on {a}")
    check(585, mm(shift(Q(2,15)),[[0,-1],[7200,0]])==[[960,-1],[7200,0]]
          and 47*15-352*2==1, "705−704=1")
    check(586, all(sign(m,b)==sign(m,-32)*sign(m,a)
                   for m in [3,5,15,21,35] for a,b in partner_map(m).items())
          and partner_map(21)[1]==19 and sign(21,19)==-1,
          "The level is 14112")
    def centered(p,a):
        return [(i*a+p//2)%p-p//2 for i in range(1,p//2+1)]

    check(587, centered(11,3)==[3,-5,-2,1,4]
          and all((-1)**sum(x<0 for x in centered(p,a))==square_signs(p)[a]
                  for p in prime_list(97) for a in range(1,p)),
          "3,−5,−2,1,4")
    check(588, [sign(m,-32) for m in [33,41,55,77,105]]==[1,1,-1,-1,1]
          and all(sign(m,-32)==(-1)**(m//4) for m in range(1,300,2)
                  if not any(m%(p*p)==0 for p in prime_list(math.isqrt(m)))),
          "residues are 1,1,7,5,1")
    def error_bound(m,t,k):
        r = math.exp(-math.pi*t/(m*math.sqrt(8)))
        return 2*r**(k+1)*(k+1-k*r)/(1-r)**2

    check(589, round(scaled_curve_sum(5,.5,100),6)==-2.266370
          and round(scaled_curve_sum(7,.5,200),6)==-3.429487
          and error_bound(5,.5,100)<.028 and error_bound(5,2,100)<1e-15
          and error_bound(7,.5,200)<.00067 and error_bound(7,2,200)<.000001,
          "positive sign 6.858975")
    check(590, sign(35,-32)==1 and sign(77,-32)==-1 and 32*77**2==189728
          and partner_map(35)[1]==partner_map(77)[1]==12, "32·5929=189728")


def ternary_slices(m,h):
    """Count both signs in x,y, returning one slice for each nonnegative z."""
    def binary(r):
        total = 0
        for a in range(-math.isqrt(r//2),math.isqrt(r//2)+1):
            t = r-2*a*a
            if math.isqrt(t)**2==t:
                total += 1 if t==0 else 2
        return total

    return [binary(m-h*z*z) for z in range(math.isqrt(m//h)+1)]


def tunnell_data(m):
    def count(h):
        v = ternary_slices(m,h)
        return 2*sum(v)-v[0]

    a,b = count(8),count(32)
    return a,b,b-Q(a,2)


def central_examples(check):
    def truncated(m,k):
        r = math.exp(-math.pi/(2*math.sqrt(2)*m))
        return (1+character_product(m,-2))*math.fsum(
            filtered_theta(m,n)*r**n/n for n in range(1,k+1))

    check(591, round(truncated(1,5),7)==.6555443 and round(truncated(3,13),7)==1.5142732
          and truncated(5,13)==0, "12r¹³/13")
    def tail(x,k):
        return 4*x**(k+1)/(1-x)

    check(592, tail(Q(7,10),19)>Q(1,100)>tail(Q(7,10),20)
          and tail(Q(3,4),16)>Q(1,10)>tail(Q(3,4),17), "K=17 is the first passing cutoff")
    def arc(x,k):
        return sum(Q((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(k+1))

    def alt(q,k):
        return sum((-q)**j/math.factorial(j) for j in range(k+1))

    def edges(m):
        return Q(314159,282844*m),Q(314160,282842*m)

    def bounds(m,l,u):
        a,b = edges(m)
        return l<alt(b,11)<alt(a,12)<u

    a,b = edges(3)
    check(593, Q(314159,100000)<16*arc(5,5)-4*arc(239,2)<16*arc(5,4)-4*arc(239,1)
          <Q(314160,100000) and Q(141421,100000)**2<2<Q(141422,100000)**2
          and bounds(1,Q(32931,100000),Q(32933,100000))
          and bounds(3,Q(69056,100000),Q(69057,100000))
          and Q(6905637,10**7)<alt(b,5)<alt(a,6)<Q(69056997,10**8),
          "P₆(a)<0.69056997")

    def enclose(m,l,u,k):
        low = high = Q(0)
        for n in range(1,k+1):
            a = Q(2*filtered_theta(m,n),n)
            low += min(a*l**n,a*u**n)
            high += max(a*l**n,a*u**n)
        return low,high,tail(u,k)

    x,y,h = enclose(1,Q(32931,100000),Q(32933,100000),13)
    z,w,g = enclose(3,Q(69056,100000),Q(69057,100000),13)
    check(594, Q('0.655490')<x<y<Q('0.655532') and h<Q('0.000002')
          and Q('1.514247')<z<w<Q('1.514279') and g<Q('0.073')
          and tail(Q('0.69057'),20)<Q('0.00544'), "0.655488<L(E₁,1)<0.655534")
    check(595, ternary_slices(17,8)==[4,6] and tunnell_data(17)==(16,4,-4)
          and tunnell_data(11)==(12,4,-2), "D(17)=−4")
    check(596, tunnell_data(33)==(16,12,4) and tunnell_data(3)==(4,4,2)
          and Q('2.53')<16*Q('0.655488')/Q('4.13')
          <16*Q('0.655534')/Q('4.12')<Q('2.55'), "16/√33")
    # Independent enumeration of all ordered, signed triples, including zeros.
    for m in range(1,106,2):
        for h,r in zip([8,32],tunnell_data(m)[:2],strict=True):
            if r!=sum(2*x*x+y*y+h*z*z==m for x,y,z in
                      product(range(-8,9),range(-11,12),range(-4,5))):
                raise ValueError(f"Signed count mismatch for {m}, {h}")
    check(597, tunnell_data(41)==(32,16,0) and tunnell_data(35)==(24,8,-4)
          and -1.2e-8<truncated(41,500)<-1.1e-8, "16−16=0")
    check(598, (-9)**3+9*41**2==120**2 and 9**2+40**2==41**2 and Q(9*40,72)==5
          and all(twist_fiber(m,p)==(p+1,[]) for m in (5,41) for p in (3,7)),
          "−729+15129=14400")
    check(599, twist_fiber(3,17)==(20,[]) and twist_fiber(5,13)==(20,[])
          and (-1+4j)*(-1-4j)==17 and filtered_theta(3,9)==0, "−1±4i")
    check(600, 32*65**2==135200 and tunnell_data(65)==(32,16,0)
          and twist_fiber(35,13)==(8,[]) and filtered_theta(35,169)==23
          and twist_fiber(65,17)==(20,[]) and filtered_theta(65,289)==-13,
          "4−17=−13")


def square_columns(p, polynomial):
    """Affine solution counts in order of increasing base coordinate."""
    return [sum((y*y-evaluate(polynomial, x)) % p == 0 for y in range(p))
            for x in range(p)]


def cubic_chart_examples(check):
    x, y, p = 4, 3, 7
    a, b = x*pow(y, -1, p) % p, pow(y, -1, p)
    check(601, (y*y-x**3-2*x) % p == 0 and (a, b) == (6, 5)
          and (1-2*a*b-x*a*a) % p == 0, "The pair [4:1]")
    check(602, [6-j for j in (5, 1, 0)] == [1, 5, 6]
          and all((5*x**4-1) % 5 != 0 for x in range(5)), "2r−5=1")
    for p in (3, 5, 7, 11, 13, 17):
        left = {(x, y) for x, y in product(range(p), repeat=2) if (y*y-x**3+x) % p == 0}
        right = {(t, v) for t, v in product(range(p), repeat=2) if (v*v-t+t**3) % p == 0}
        pairs = {(pow(x, -1, p), y*pow(x, -2, p) % p) for x, y in left if x}
        if pairs != right-{(0, 0)} or len(pairs) != len(left)-1:
            raise ValueError(f"Chart identification failed at {p}")
    check(603, square_columns(7, [0, -1, 0, 1]) == [1, 1, 0, 0, 2, 2, 1]
          and 2*pow(4, -2, 7) % 7 == 1, "1,1,0,0,2,2,1")
    t, v, p = 2, 2, 7
    d = (1+2*t*t) % p
    a, b = v*pow(d, -1, p) % p, t*v*pow(d, -1, p) % p
    h = (1-2*a*b) % p
    check(604, (a, b, h) == (1, 2, 4) and d*h % p == 1
          and ((a*a)*pow(h, -1, p) % p, a*pow(h, -1, p) % p) == (t, v), "a/h=2")
    check(605, [-2*i-3*j for i, j in [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1)]]
          == [0, -2, -3, -4, -5] and 1-2 == -1, "0,−2,−3,−4,−5")
    check(606, [(-s) % 5 for s in (0, 2, 4)] == [0, 3, 1]
          and square_columns(5, [0, 1]) == [1, 2, 0, 0, 2], "determinants are 0,3,1")
    check(607, square_columns(11, [0, -1, 0, 1])[2:4] == [0, 0]
          and [1+pow(-1, j) for j in range(1, 5)] == [0, 2, 0, 2], "0,2,0,2")
    check(608, [x for x in range(5) if (x**3+1) % 5 == 0] == [4]
          and square_signs(5)[-3 % 5] == -1, "smallest extension degree is 2")
    check(609, -4+6 == 2 and [2*(3-2-i) for i in range(2)] == [2, 0],
          "2g−2=−4+6=2")
    check(610, [sum(square_columns(5, [1, 0, 0, 0, c])) + 1 + square_signs(5)[c]
                for c in (1, 2)] == [4, 2], "N=2 and 6−2=4")


def cover_chart_powers(check):
    f = [1, -1, 0, 0, 0, 1]
    reduced = [a+b for a, b in zip(f, [0, 2, 0, 0, 0, 0])]
    check(611, reduced == [1, 1, 0, 0, 0, 1] and 2*3-5 == 1, "fixed part is x⁵+x+1")
    common = [(x, y) for x in range(1, 5) for y in range(5) if (y*y-x**3+x) % 5 == 0]
    check(612, len(common) == 6 and all((x**4-1+x*y-y*pow(x, -3, 5)) % 5 == 0 for x, y in common),
          "six rational overlap entries agree")
    # Keys give the power of x and the exponent of y reduced to zero or one.
    left = Counter({(2, 0): 1, (1, 1): 1})
    left.subtract({(0, 0): -1, (-1, 0): -3, (-3, 1): 4})
    check(613, left == {(2, 0): 1, (1, 1): 1, (0, 0): 1, (-1, 0): 3, (-3, 1): -4},
          "v₀=−1−3t+4tv")
    powers = {2: 1, -1: 5, -4: -1}
    check(614, [{j: b % p for j, b in powers.items() if -2 < j < 0 and b % p}
                for p in (5, 7)] == [{}, {-1: 5}], "At seven we retain 5[y/x]")
    check(615, min(2*2-3, 4*2-3) > 0 and 2 % 5 != 0, "part 2/v")
    orders = [2*i+3*j for i in range(8) for j in range(2)]
    check(616, [sum(k <= bound for k in orders) for bound in (0, 1, 5)] == [1, 1, 5]
          and len(set(orders)) == len(orders), "dimensions 1,1,5")
    check(617, [7-2*j for j in (3, 2, 1)] == [1, 3, 5] and 8-4 == 2*3-2,
          "2g−2=4")
    check(618, (2*3*pow(2, -1, 5)) % 5 == 3 and 2*4*pow(2, -1, 7) % 7 == 4,
          "the measurement is 3 modulo five")
    check(619, [(a, b) for a, b in product(range(5), repeat=2)
                if (a+b) % 5 == 4 and (2*a-b) % 5 == 1] == [(0, 4)]
          and (2-2) % 3 == (1+2) % 3 == 0, "a=0 and b=4")
    terms = {-1: 2, -2: -3, -3: 4}
    check(620, [sum(c for j, c in terms.items() if j+i == -1) % 7 for i in range(2)] == [2, 4]
          and square_signs(7)[3] == -1 and math.gcd(18, 7) == 1, "2 and −3≡4")


def cover_power_coefficients(p, polynomial):
    result = [1]
    for _ in range((p-1)//2):
        result = [c % p for c in multiply(result, polynomial)]
    return result


def gap_matrix(p, polynomial, genus=2):
    c = cover_power_coefficients(p, polynomial)
    return [[c[p*j-i] for j in range(1, genus+1)] for i in range(1, genus+1)]


def count_over_25(a, b):
    """Count y²=x³+(a+bu)x with u²=2. Return affine counts grouped by Im(x)."""
    def mul(u, v):
        c, d = u
        e, f = v
        return (c*e+2*d*f) % 5, (c*f+d*e) % 5

    elements = list(product(range(5), repeat=2))
    squares = Counter(mul(y, y) for y in elements)
    totals = [0]*5
    for x in elements:
        e, f = mul(x, x)
        totals[x[1]] += squares[mul(x, (e+a, f+b))]
    return totals


def frobenius_on_gaps(check):
    check(621, [math.comb(5, i) % 5 for i in range(6)] == [1, 0, 0, 0, 0, 1]
          and math.comb(3, 1) % 7 == 3, "class 3[h]")
    check(622, [gap_matrix(p, [0, -1, 0, 1], 1)[0][0] for p in (5, 7, 13, 17)] == [3, 0, 6, 2]
          and pow(6, 4, 17) == 4 and gap_matrix(17, [0, -4, 0, 1], 1) == [[2]], "70c⁴")
    check(623, square_columns(7, [1, 0, 0, 1]) == [2, 2, 2, 1, 2, 1, 1]
          and gap_matrix(7, [1, 0, 0, 1], 1) == [[3]], "N=12 and a=−4≡3")
    check(624, [5-sum(square_columns(5, [b, 1, 0, 1])) for b in (1, 2)] == [-3, 2]
          and [a for a in range(-13, 14) if a*a <= 52 and a % 13 == 6] == [-7, 6],
          "residue 6 admits −7 and 6")
    # If u²=2, multiplication by 1+u has rows (1,2), (1,1).
    def times_basis(z):
        return [(v % 5) for v in mv([[1, 2], [1, 1]], z)]

    check(625, times_basis([1, 1]) == [3, 2] and times_basis([1, -1]) == [4, 0]
          and times_basis([2, 2]) == [1, 4], "ordinary square is 3+2u")
    check(626, math.comb(62, 31)*(-1)**31 % 5 == pow(3, 31, 5) == 2
          and (4-8) % 5 == 1, "27≡2")
    check(627, count_over_25(1, 1) == [1, 4, 5, 5, 4] and count_over_25(0, 1) == [9, 6, 6, 6, 6]
          and 26-34 == -8 and -8 % 5 == 2, "N=34")
    quintic = [1, -1, 0, 0, 0, 1]
    check(628, gap_matrix(7, quintic) == [[1, 0], [3, 0]]
          and gap_matrix(3, quintic) == [[0, 1], [2, 0]], "columns are (1,3) and (0,0)")
    sextic = [1, 0, 0, 0, 0, 0, 3]
    check(629, gap_matrix(7, sextic) == [[2, 0], [0, 6]] and sum(square_columns(7, sextic)) == 14
          and square_signs(7)[3] == -1, "N=14 and a=−6≡1")
    f = [1, 2, 0, 0, 0, 1]
    check(630, gap_matrix(7, [1, 0, 0, 0, 0, 1]) == [[0, 0], [3, 0]]
          and gap_matrix(7, f) == [[5, 0], [3, 0]] and sum(square_columns(7, f)) == 9
          and mv(mm(gap_matrix(7, f), gap_matrix(7, f)), [1, 0]) == [25, 15]
          and (4**5+4+1) % 7 == (5*4**4+1) % 7 == 0, "N=10 and a=−2≡5")


def etale_site_examples(check):
    def lifts(b, d):
        return [c for c in range(7) if (2*b*c-d) % 7 == 0]

    check(631, lifts(2, 1) == [2] and lifts(-2, 1) == [5] and not lifts(0, 1)
          and len(lifts(0, 0)) == 7 and (-1) % 5 == 4, "the requested lift is 3+ε")
    check(632, square_signs(7)[6] == -1 and len({s for s in range(7) if s or s-1}) == 7
          and all(y**5 % 5 == y for y in range(5)), "field map would be injective")
    # Idempotent (1-uz)/2 in the self-overlap: evaluate at z=u and z=-u.
    check(633, [(1-sign*6)*pow(2, -1, 7) % 7 for sign in (1, -1)] == [1, 0],
          "u⁻¹=−u")
    check(634, [(a, b) for a, b in product(range(7), repeat=2) if b == -b % 7]
          == [(a, 0) for a in range(7)] and 6 % 7 == 6, "last entry descends as 6")
    roots = [r for r in range(7) if r*r % 7 == 2]
    check(635, [v for v in product(roots, repeat=2) if v[0] == v[1]] == [(3, 3), (4, 4)],
          "Exactly (3,3) and (4,4)")
    check(636, [1+pow(square_signs(5)[3], r) for r in (1, 2, 3)] == [0, 2, 0],
          "counts are 0,2,0")
    check(637, [sum(all(v[j] == v[(j+r) % 3] for j in range(3))
                    for v in product(range(3), repeat=4)) for r in (1, 2, 3)] == [9, 9, 81],
          "9,9,81")
    check(638, [sum((w*w-s*s) % 7 == 0 for w in range(7)) for s in range(7)]
          == [1, 2, 2, 2, 2, 2, 2], "two disjoint sections")
    check(639, [len({(a, a) for a in range(p)} & {(a, -a % p) for a in range(p)})
                for p in (5, 2)] == [1, 2], "both proposed lines coincide")
    check(640, all((x**3-x-1) % 3 != 0 for x in range(3))
          and all((x**3+x+1) % 2 != 0 for x in range(2))
          and [math.gcd(r, 3) for r in range(1, 7)] == [1, 1, 3, 1, 1, 3], "1,1,3,1,1,3")


def character_lines(check):
    check(641, [square_signs(11)[s] for s in (5, 6)] == [1, -1]
          and [square_signs(7)[s] for s in (2, 3)] == [1, -1], "full trace 0 and K trace −1")
    check(642, [square_signs(7)[(x**3-x) % 7] for x in range(2, 6)] == [-1, -1, 1, 1]
          and square_columns(5, [1, 0, 1]) == [2, 0, 1, 1, 0], "traces 1,−1,−1")
    check(643, all(square_signs(5)[x]*square_signs(5)[2*x % 5] == -1 for x in range(1, 5))
          and [square_signs(7)[(x*x-1) % 7] for x in (2, 4)] == [-1, 1],
          "signs −1 and 1")
    check(644, [(5**j-1)*(-1)**j for j in (1, 2)] == [-4, 24]
          and [5**j*(-1)**j for j in (1, 2)] == [-5, 25], "−4 and −5")
    check(645, [next(k for k in range(3) if pow(2, k, 7) == x*x % 7) for x in (2, 3, 6)]
          == [2, 1, 0] and [sum(u**3 % 7 == x for u in range(7)) for x in (2, 3, 6)]
          == [0, 0, 3], "The trace is ζ² and there are no rational roots")
    check(646, (0-3) % 5 == 2 and 2*3 % 5 == 1 and sorted(3*j % 5 for j in range(5))
          == list(range(5)), "eigenvalue is ζ⁶=ζ")
    check(647, (2*2 % 5, (2**2-2*3**2) % 5) == (4, 1)
          and (0-4) % 5 == 1, "norm 4−18≡1")
    check(648, [((a*a+b*b) % 3, 2*a % 3) for a, b in ((1, 1), (0, 1), (2, 1))]
          == [(2, 2), (1, 0), (2, 1)] and square_signs(5)[4] == 1, "tensor scalar is −ζ")
    # In F9 with i²=-1, x³ is the conjugate, so x³-x=b i for x=a+bi.
    check(649, all((a**3-a) % 3 == 0 for a in range(3))
          and [(-2*b*b) % 3 for b in range(3)] == [0, 1, 1], "field trace is 1")
    # G(2) = z²-z. Reduce its square using z³=1, then z²+z=-1.
    square = multiply([0, -1, 1], [0, -1, 1])
    reduced = [sum(square[j::3]) for j in range(3)]
    check(650, reduced == [-2, 1, 1] and reduced[0]-reduced[2] == -3
          and (2*(1+1)) % 3 == 1 and square_signs(3)[2] == -1, "G(2)²=ζ−2+ζ²=−3")


def adic_model_examples(check):
    check(651, [sum(pow(x, n, 7) == 1 for x in range(7)) for n in (6, 7, 14)] == [6, 1, 2]
          and [pow(7, r, 9) for r in (1, 2, 3)] == [7, 4, 1], "7,4,1")
    check(652, [x for x in range(125) if x % 25 == 19 and x % 5 == 4]
          == [19, 44, 69, 94, 119] and 17 % 9 == 8 and 16 % 9 == 7, "19,44,69,94,119")
    check(653, [x for x in range(9) if (2*x) % 9 % 3 == x % 3] == [0, 3, 6]
          and 7 % 5 == 2 and 7 % 25 != 2, "7 versus 2 modulo twenty-five")
    check(654, all(3**n % 3**n == 0 and 3**n % 3**(n+1) != 0 for n in range(1, 17))
          and all(Q(1, 3**n)*3**n == 1 for n in range(1, 17)), "rational dimension is 2")
    check(655, 17*13 % 27 == 5 and (31*17 % 125) % 25 == (6*17) % 25 == 2
          and (2*31*17 % 125) % 25 == 4, "4≠2 modulo twenty-five")
    check(656, [pow(5, -1, 3**n) for n in range(1, 5)] == [2, 2, 11, 65]
          and pow(7, -1, 25) == 18 and Q(1, 49)**2 == Q(1, 2401), "7·18=126")
    m = [[0, -5], [1, -2]]
    form = [[0, 1], [-1, 0]]
    check(657, mm(list(zip(*m)), mm(form, m)) == [[0, 5], [-5, 0]]
          and det(m) == 5 and trace(m) == -2, "1+2T+5T²")
    upper = [[3, 5, 1], [0, -1, 4], [0, 0, 2]]
    check(658, trace(mm(upper, upper)) == 14 and trace(mm([[3, 5], [0, -1]], [[3, 5], [0, -1]])) == 10
          and trace([[2, 1], [0, 2]]) == 4, "9+1=10")
    sums = [1+3**r-(u**r+(-2)**r+5**r)+5**r for u, r in ((3, 1), (3, 2), (4, 1))]
    check(659, sums == [3, -3, 2], "10−38+25=−3")
    models = [(p, [[0, -p], [1, a]]) for p, a in ((5, -2), (7, -4))]
    check(660, [(det(f), p+1-trace(f), p*p+1-trace(mm(f, f))) for p, f in models]
          == [(5, 8, 32), (7, 12, 48)] and sum(square_columns(7, [1, 0, 0, 1]))+1 == 12,
          "N₂=50−2=48")


def compact_curve_examples(check):
    check(661, sum(x != 3 for x in range(49))+1 == 49 and 7**2 == 49, "48 remain")
    check(662, [sum(x not in (0, 1) for x in range(5**r)) for r in (1, 2)] == [3, 23]
          and len({(b-a, c-a) for a, b, c in product(range(2), repeat=3) if a == 0}) == 4,
          "25−2=23")
    check(663, [3**r+1-(1+sum((i+r) % 3 == i for i in range(3))) for r in (1, 2, 3)]
          == [3, 9, 24], "3,9,24")
    counts5 = square_columns(5, [1, 1, 0, 1])
    check(664, 1+sum(counts5) == 9 and counts5[1] == 0
          and 26-((-3)**2-10)-2 == 25, "second complete count 27")
    check(665, 1+sum(square_columns(7, [0, 0, 3, 1])) == 9 and 7**3+1-(-1)**3 == 345
          and [1+sum(square_columns(5, [0, 0, a, 1])) for a in (1, 2)] == [5, 7], "9 and 345")
    check(666, rank2([[-1, 1], [-1, 1]]) == 1 and [2*(q+1)-2 for q in (5, 25)] == [10, 50],
          "1−1+10=10")
    check(667, [1-(-7)**r for r in (1, 2)] == [8, -48]
          and [7**r-(-1)**r for r in (1, 2)] == [8, 48], "48 and −48")
    check(668, [(5**r-(-1)**r)*(5**r-1) for r in (1, 2)] == [24, 576]
          and (-5)**2+5**2 == 50, "576=24²")
    cycle = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]
    check(669, trace(cycle) == trace(mm(cycle, cycle)) == 0
          and 3**3-trace(mm(mm(cycle, cycle), cycle)) == 24, "27−3=24")
    check(670, 49*61 == 2401+588 == 2989 and ((9-1)*5, (27-3)*25) == (40, 600)
          and multiply([1, 0, -25], [1, 15, 125]) == [1, 15, 100, -375, -3125], "40,600")


def cubic_sign_examples(check):
    check(671, square_signs(5)[2] == -1 and 1+square_signs(5)[2] == 0
          and len([r for r in range(5) if (r*r-2) % 5 == 0]) == 0, "opposite trace is −1")
    # A proper map can have a nonzero degree-two fiber class: P¹ over F5 has
    # six rational points, with five coming from the top trace.
    check(672, [(q**2-1)//(q-1) for q in (5, 25)] == [6, 26],
          "projective fiber has 6 and 26 points")
    check(673, [a-b for a, b in zip([1, 4, 1], [1, 0, 1])] == [0, 4, 0]
          and [a-b for a, b in zip([1, 2, 1], [1, 0, 1])] == [0, 2, 0], "0,4,0")
    check(674, [(s, (s-2), (s-1)) for s in (4, 6)] == [(4, 2, 3), (6, 4, 5)]
          and 0-5+1 == 2-6, "sign dimensions are 0,4,0")
    check(675, count_over_25(-1, 0) == [7, 8, 4, 4, 8] and 49+1+14 == 64, "7,8,4,4,8")
    signs = [n-1 for n in square_columns(13, [0, -1, 0, 1])]
    check(676, sum(signs) == -6 and 2*13-sum(signs)**2 == -10
          and sum(signs)**2-13 == 23 and eta_coefficients(13)[13] == 6, "1+6T+23T²")
    check(677, multiply([1, -1], [1, 2, 5]) == [1, 1, 3, -5]
          and 49+1-4-1+13 == 58, "1+T+3T²−5T³")
    turn = [[0, -1], [1, 0]]
    check(678, square_signs(5)[3] == -1 and trace(turn) == 0 and trace(mm(turn, turn)) == -2
          and square_signs(7)[4] == 1, "old sums 2,6 gives 2,8")
    check(679, [1+sum(square_columns(13, [0, -c, 0, c])) for c in (1, 2)] == [8, 20]
          and (13**2+1)-(6**2-26) == 160 and sum(square_columns(5, [0, -2, 0, 2]))+1 == 4,
          "first counts are 8 and 4")
    other = [n-1 for n in square_columns(11, [1, -1, 0, 1])]
    check(680, sum(other) == -2 and other[2] == -1 and 22-sum(other)**2 == 18
          and 22-sum(other)**2-other[2]**2 == 17, "second sums are 18 and 17")


def genus_two_counts(p, c, f):
    """Count a monic odd-degree example over p and over p² with u²=c."""
    heights = square_table(p, c)
    n2 = 1
    for x, y in product(range(p), repeat=2):
        a = b = 0
        for v in reversed(f):
            a, b = (x*a+c*y*b+v) % p, (x*b+y*a) % p
        n2 += heights[a, b]
    return 1+sum(square_columns(p, f)), n2


def genus_two_examples(check):
    check(681, [genus_two_counts(3, 2, f) for f in ([1, 0, 0, 0, 0, 1], [0, -1, 0, 0, 0, 1])]
          == [(4, 10), (4, 6)] and math.gcd(5, 26) == 1, "Both first traces are zero")
    f = [1, -1, 0, 0, 0, 1]
    check(682, genus_two_counts(3, 2, f) == (7, 15)
          and genus_two_counts(3, 2, [2*i for i in f]) == (1, 15), "N₂=15 and s₂=−5")
    check(683, ((-3)**2+5)//2 == 7 and (9-4) % 2 == 1 and (6-10)//2 == -2,
          "e₂=(9−(−5))/2=7")
    check(684, (3*(-3), 3**2, 7*(-2)) == (-9, 9, -14), "1+2T+14T³+49T⁴")
    a, b = -3, 7
    poly = [1, -a, b, -3*a, 9]
    check(685, poly == [1, 3, 7, 9, 9] and [i % 3 for i in poly] == [1, 0, 1, 0, 0]
          and genus_two_counts(7, 3, [1, 2, 0, 0, 0, 1]) == (10, 46), "1+3T+7T²+9T³+9T⁴")
    s = [4]
    for r in range(1, 6):
        s.append(-sum(poly[j]*s[r-j] for j in range(1, min(r, 5)))
                 - (r*poly[r] if r < 5 else 0))
    check(686, s == [4, -3, -5, 9, -1, 12]
          and [3**r+1-s[r] for r in range(1, 6)] == [7, 15, 19, 83, 232], "244−12=232")
    orbits = [0, 7, 4, 4, 17, 45]
    check(687, [sum(d*orbits[d] for d in range(1, r+1) if r % d == 0) for r in range(1, 6)]
          == [7, 15, 19, 83, 232] and (81-15) % 4 == 2, "B(5)=(232−7)/5=45")
    check(688, 3+math.sqrt(5) < 4*math.sqrt(3) < 3+math.sqrt(17)
          and 9-4*(9-6) == -3, "discriminant 9−12=−3")
    check(689, [v*(-1)**i for i, v in enumerate(poly)] == [1, -3, 7, -9, 9]
          and (15-1)//2 == 7 and (46-6)//2 == 20, "degree-two orbit count rises from 18 to 20")
    models = [[1, 1, 0, 0, 0, 1], [0, -1, 0, 0, 0, 1], [1, 2, 0, 0, 0, 1]]
    check(690, [genus_two_counts(5, 2, f) for f in models] == [(6, 46), (6, 6), (6, 26)]
          and 5**4+1+4*25 == 726, "N₄=626+100=726")


def legendre_examples(check):
    def traces(p):
        return [p-sum(square_columns(p, [0, t, -1-t, 1])) for t in range(p)]
    a = traces(7)
    b = traces(13)
    check(691, a == [-1, 1, 0, 4, 0, -4, 0] and traces(5)[2:] == [-2, 2, -2],
          "The traces are −2,2,−2")
    check(692, b[:2] == [1, 1] and sum(14-i for i in b[2:]) == 156, "11·14+2=156")
    signs = square_signs(5)
    check(693, [signs[(2-i) % 5]*signs[(4-i) % 5] for i in range(5)] == [-1, -1, 0, 1, 0]
          and sum(signs[(i*(i-1)) % 5] for i in range(5)) == -1, "products are −1,−1,0,1,0")
    check(694, sum(x*x for x in a) == 34 and sum(x*x for x in a[2:]) == 32
          and Q(4)-Q(2, 3)**2 == Q(32, 9), "35−1−2=32")
    check(695, [sum(x*x-k*13 for x in b[2:]) for k in (0, 1, 2)] == [140, -3, -146],
          "140, −3 and −146")
    old = [49+1-genus_two_counts(7, 3, [0, t, -1-t, 1])[1] for t in range(2, 7)]
    check(696, sum(old) == -38 and sum(x*x-49 for x in old) == 351
          and (-3-351)//2 == -177, "−3−351=−354")
    check(697, old[1] == 2 and old[2] == -14 and old[2]**2-49 == 147, "196−49=147")
    # Solve the two shear equations on a small integer box, by evaluation.
    fixed = []
    for d, e, f in product(range(-2, 3), repeat=3):
        def form(x, y):
            return d*x*x + e*x*y + f*y*y
        if all(form(x, y) == form(x+y, y) == form(x, x+y) for x, y in product(range(3), repeat=2)):
            fixed.append((d, e, f))
    check(698, fixed == [(0, 0, 0)], "A=B=0")
    power = [3]*4
    e = [1]
    for i in range(1, 4):
        e.append(sum((-1)**(j-1)*e[i-j]*power[j] for j in range(1, i+1))//i)
    check(699, e == [1, 3, 3, 1], "1−3T+3T²−T³")
    check(700, b[2:] == [6, -2, -2, -2, 2, -6, 2, -2, -2, -2, 6]
          and [3+a[3]**2-7, 3+old[1]**2-49] == [12, -42], "new middle traces are 12 and −42")


def matrix_orbit_examples(check):
    check(701, multiply([1, -13], [1, 26-36, 169]) == [1, -23, 299, -2197]
          and Q(4**2, 7)-1 == Q(9, 7), "36/13−1=23/13")
    check(702, (1j)**2+1j+1 == 1j and (1j)*(-1j) != 1*(-1),
          "normalized symmetric trace is 1+i−1=i")
    h = [[5, 2], [0, 1]]
    check(703, [mm(h, [[c, 1], [0, 1]]) for c in [2, 5]]
          == [[[10, 7], [0, 1]], [[25, 7], [0, 1]]], "determinant 2, a unit")
    check(704, Q(5, 25) == Q(1, 5) and Q(5, 25)/25 == Q(1, 125), "giving 1/125")
    check(705, det([[5, 10], [15, 55]]) == 125 and math.gcd(5, 10, 15, 55) == 5
          and 125//5 == 25, "275−150=125")
    check(706, [(a, b) for a in range(-4, 5) for b in range(a, 6) if a+b == 4 and b-a == 2]
          == [(1, 3)], "The pair is (1,3), the inverse is (−3,−1)")
    def line_set(x, y):
        return frozenset((k*x % 3, k*y % 3) for k in range(3))
    lines = [line_set(j, 1) for j in range(3)]+[line_set(1, 0)]
    check(707, len(set(lines)) == 4 and [lines.index(frozenset((y, x) for x, y in line))
          for line in lines] == [3, 1, 2, 0], "Both 1 and 2 are fixed")
    check(708, mm([[2, 5], [6, 9]], [[3, -1], [-2, 1]]) == [[-4, 3], [0, 3]]
          and mm([[1, 5], [5, 0]], [[0, 1], [-1, 0]]) == [[-5, 1], [0, 5]],
          "rows (−5,1),(0,5)")
    check(709, len({frozenset((x, y) for x, y in product(range(9), repeat=2)
                             if (a*x+b*y) % 9 == 0)
                    for a, b in product(range(9), repeat=2) if a % 3 or b % 3}) == 12
          and sum(5**j for j in range(4)) == 156, "156 sublattices of index 125")
    check(710, mm([[1, Q(1, 5)], [5, 26]], [[26, -5], [-5, 1]]) == [[25, -Q(24, 5)], [0, 1]]
          and (625**2-125**2)//(625-125) == 750, "5³·6=750 terms")


def cyclic_shell_values(p, t, d, n):
    """Cyclic sums by subtracting the scaled inner layers from all indices."""
    all_indices = [1, t]
    for _ in range(2, n+1):
        all_indices.append(t*all_indices[-1]-p*d*all_indices[-2])
    return [1, t]+[all_indices[r]-d*all_indices[r-2] for r in range(2, n+1)]


def spherical_examples(check):
    def invertible_lifts(m, p):
        return sum((a*d-b*c) % p != 0 for a, b, c, d in product(range(m), repeat=4))
    check(711, [invertible_lifts(n, 2) for n in (2, 4)] == [6, 96]
          and sum([2, -1, 5])/3 == 2, "96 matrices and 32 images per line")
    check(712, Q(invertible_lifts(5, 5), 5**6) == Q(96, 3125)
          and invertible_lifts(3, 3) == 48, "96/3125")
    x, y = [[1, 1], [0, 1]], [[3, 0], [0, 1]]
    check(713, mm(x, y) == [[3, 1], [0, 1]] and mm(y, x) == [[3, 3], [0, 1]],
          "upper right entries are 1 and 3")
    check(714, [cyclic_shell_values(5, 2j, d, 2)[2] for d in (-1, 1)] == [2, -10],
          "−4−6(−1)=2")
    check(715, cyclic_shell_values(5, 6, 1, 4) == [1, 6, 30, 150, 750]
          and 750+5*30 == 6*150, "750+5·30=900")
    h = cyclic_shell_values(5, -2, 1, 3)
    check(716, h == [1, -2, -2, 14] and [h[2]+1, h[3]+h[1]] == [-1, 12],
          "cyclic ones are −2 and 14")
    check(717, cyclic_shell_values(3, 4, 1, 3)[3] == 4**3-7*4 == 36, "D⁻¹H₃")
    check(718, [(t.conjugate() == -t, abs(t) <= 4) for t in (3j, 2+1j, 5j)]
          == [(True, True), (False, True), (True, False)], "Only 3i passes both")
    check(719, sum(1 for x in range(9))+sum(1 for x in range(9) if x % 3 == 0) == 12
          and det([[12, 0], [0, 12]]) == 144, "12 times the identity")
    h = cyclic_shell_values(5, 2j, -1, 5)
    check(720, h[2:] == [2, 14j, -18, 34j] and h[2]*h[3] == h[5]-4*h[3]+25*h[1] == 28j
          and 3750+4*150+25*6 == 30*150, "34i−56i+50i=28i")


def section_examples(check):
    check(721, Q(1, 3)**(2-(-1)) == Q(1, 27) and (1j)**2*(-1)**(-1) == 1,
          "ratio has magnitude 1/27")
    def weight(p, u, v, a, b):
        return p**((b-a)/2)*u**a*v**b
    check(722, [weight(5, 2, -1, a, b) for a, b in ((1, 1), (0, 2), (1, 1))] == [-2, 5, -2],
          "values are −2, 5 and −2")
    check(723, 5*weight(5, 1, 1j, 1, 1)+weight(5, 1, 1j, 0, 2) == -5+5j
          and abs(7*weight(7, (2+1j*math.sqrt(3))/math.sqrt(7), 1, 1, 0)
                  + 2-1j*math.sqrt(3)-4) < 1e-12,
          "−5+5i")
    check(724, [16-7*d for d in [1, -1]] == [9, 23] and 5*(1+1j+1j**2) == 5j, "4 and 23")
    check(725, (1+1j)**3/1j - 3*(1+1j) == 1/1j + 1j**2 == -1-1j
          and Q(2, 3)+Q(3, 2) == Q(13, 6), "1/i+i²=−1−i")
    check(726, cyclic_shell_values(3, 0, -1, 4)[4] == 12
          and sum(v*(-1)**j for j, v in enumerate([9, 6, 6, 6, 9])) == 12,
          "9,6,6,6,9")
    check(727, all(abs(weight(3, 1j*math.sqrt(3), 1j/math.sqrt(3), a, b)-1j**(a+b)) < 1e-12
                   for a, b in product(range(-3, 4), repeat=2)), "so T gives 4i")
    check(728, 12 < Q(49, 4) < 16 and Q(4, 3)+2+Q(3, 4) == Q(49, 12)
          and Q(5, 4)+2+Q(4, 5) == Q(81, 20), "square 49/4 exceeds 12")
    z, w = 2+3j, -2+3j
    check(729, z+w == 6j and z*w == -13 and abs(z/w+w/z-Q(10, 13)) < 1e-12, "36/13−2=10/13")
    z, w = 2-1j, -2-1j
    check(730, z+w == -2j and z*w == -5 and sum(z**i*w**(2-i) for i in range(3)) == 1
          and sum(z**i*w**(3-i) for i in range(4)) == -12j, "8i−20i=−12i")


def edge_examples(check):
    p = 3
    a = sum(1 if d else -p for c, d in product(range(p), repeat=2) if c or d)
    check(731, a == 0 and (1-p)/2 == -1, "Thus F vanishes")
    h = cyclic_shell_values(3, 0, -1, 4)
    check(732, h == [1, 0, 4, 0, 12] and cyclic_shell_values(5, -2j, -1, 2)[2] == 2,
          "their sum is 12")
    m = multiply([1, -1j], [1, -0.2j])
    check(733, m == [1, -1.2j, -0.2] and sum(Q(1, 5)**k for k in range(3)) == Q(31, 25),
          "−31/25")
    check(734, [Q(-t-6*d, 30) for t, d in [(20, -1), (0, 1)]] == [Q(-7, 15), Q(-1, 5)]
          and Q(1+4*Q(2, 4), 9) == Q(1, 3), "−7/15")
    def even_mass(p, s, k):
        return Q((p+1)*p**(2*k-1), p**(k*s))
    check(735, all(even_mass(5, 2, k) == Q(6, 5) for k in range(1, 10))
          and 1+even_mass(5, 4, 1)/(1-Q(1, 25)) == Q(21, 20)
          and 1+even_mass(3, 3, 1)/(1-Q(1, 3)) == Q(5, 3), "21/20")
    check(736, len({(2+c) % 5 for c in range(5)}) == 5 and sum([3]+[-1]*3) == 0,
          "average is (3+3·(−1))/4=0")
    m = [[0, -1], [5, -2]]
    check(737, mm(m, m) == [[-5, 2], [-10, -1]], "2e−w")
    def chain(p, lam):
        n = [[-lam, -lam*lam/p], [p, lam]]
        return abs(n[0][0]/p + lam/p) < 1e-12 and n[1][0]/p == 1 and max(
            abs(x) for row in mm(n, n) for x in row) < 1e-12
    def line_test(p):
        lam = 1j*math.sqrt(p)
        return abs(1j/math.sqrt(p)*lam + 1) < 1e-12 and abs(p*1j/math.sqrt(p)-lam) < 1e-12
    check(738, line_test(3) and chain(3, 1j*math.sqrt(3)), "X²−2i√3X−3")
    m = [[1, 4], [0, 5]]
    check(739, mm(m, [[7], [4]]) == [[23], [20]] and mm([[-1, 1]], m) == [[-1, 1]],
          "image is (23,20)")
    check(740, line_test(5) and chain(5, 1j*math.sqrt(5))
          and mm([[-1, 1]], [[-1, -4], [0, -5]]) == [[1, -1]], "ranks are 2, 2, 1")


def whittaker_examples(check):
    def phase(q):
        return cmath.exp(2j*math.pi*q)
    def stable(k):
        return sum([2, -1, 1, 1][j]*sum(phase(-k*b/5**j)
                   for b in range(5**j) if not j or b % 5) for j in range(4))
    check(741, abs(stable(1)-3) < 1e-10 and abs(stable(5)+7) < 1e-10, "result is −7")
    check(742, abs(1+Q(2, 5)*sum(phase(-b/5) for b in range(1, 5))-0.6) < 1e-12,
          "(3/5)exp(2πi/5)")
    check(743, abs(phase(4/27*9)-phase(1/3)) < 1e-12 and abs(phase(4/3)-1) > 1.7,
          "take t=9 to give yt=4/3")
    def complete(u, v, m):
        return sum(u**j*v**(m-j) for j in range(m+1))
    u, v = (3j+math.sqrt(3))/2, (3j-math.sqrt(3))/2
    check(744, all(abs(complete(u, v, j)/3**j-a) < 1e-12
                   for j, a in enumerate([1, 1j, -2/3, -1j/3])), "3w₃=−2i+i")
    check(745, [complete(1, 1j, j) for j in range(1, 6)] == [1+1j, 1j, 0, 1, 1+1j],
          "w₃=0 and w₄=1/9")
    check(746, abs(sum(complete(1j, -1j, j)/3**j for j in range(40))-0.9) < 1e-12
          and Q(9, 10)*Q(2, 3) == Q(3, 5), "reciprocal gives 9/10")
    check(747, abs(sum((j+1)*(-1/3)**j for j in range(50))-9/16) < 1e-12
          and sum([1, -1]) == 0, "9/16 and equals")
    def gauss(chi, b):
        p = len(chi)
        return sum(c*phase(b*x/p) for x, c in enumerate(chi))/(p-1)
    a, b, c = [gauss([0, 1, 1j, -1j, -1], k) for k in (1, 2, 4)]
    check(748, abs(b+1j*a)+abs(c+a)+abs(abs(a)**2-5/16) < 1e-11, "−iC and −C")
    check(749, Q(1, 9)**(-1) == 9 and complete(1j, -1j, 2)/3 == -1/3
          and 3*Q(-3) == -9, "−9 times the original")
    chi = [0]+[1 if x in {a*a % 13 for a in range(13)} else -1 for x in range(1, 13)]
    check(750, [complete(2+3j, -2+3j, j) for j in range(4)] == [1, 6j, -23, -60j]
          and abs(gauss(chi, 1)+gauss(chi, 2)) < 1e-12 and abs(abs(gauss(chi, 1))**2-13/144) < 1e-12,
          "−60i/2197")


def adelization_examples(check):
    check(751, all(det([[1, 1], [1, p+1]]) % p == 0 and det([[1, 1], [1, p+2]]) % p == 1
                   for p in (3, 5, 7, 11)), "determinant congruent to one")
    r = Q(-5, 3)
    check(752, Q(4, 3)-r == 3 and Q(1, 3)-r == 2 and r.numerator % 5 == 0, "r=−5/3")
    check(753, all(((x-4*y) % 5 == 0) == ((x*3-2*y) % 5 == 0)
                   for x, y in product(range(5), repeat=2)) and det([[Q(5, 2), 2], [0, 1]]) == Q(5, 2),
          "determinant 5/2")
    h = [[Q(6, 5), Q(2, 5)], [0, 2]]
    check(754, mm([[Q(5, 2), Q(-1, 2)], [0, 1]], h) == [[3, 0], [0, 2]], "(6/5,2/5),(0,2)")
    check(755, mv([[0, 1], [-1, 10]], [6, 2]) == [2, 14] and det([[10, -1], [1, 0]]) == 1,
          "entry 14 after")
    check(756, abs(2**3*cmath.exp(-6j*math.pi/12)+8j) < 1e-12, "−8i f(−1+2i)")
    check(757, Q(1, 49)*49 == 1 and Q(-2, 49)*49 == -2 and math.gcd(49, 11) == 1, "−2/49")
    def period(n, c):
        return next(k for k in range(1, n+1) if (k*c*c) % n == 0)
    check(758, [period(n, c) for n, c in ((11, 1), (12, 2), (18, 3), (18, 6))] == [11, 3, 2, 1],
          "width two and finite mass 1/2")
    check(759, abs(sum(2+3*cmath.exp(2j*math.pi*j/11)-cmath.exp(4j*math.pi*j/11)
                       for j in range(11))/11-2) < 1e-12, "eleven leaves 2")
    check(760, abs(1/(1-1j/5)-(25+5j)/26) < 1e-12 and abs(1/(2-1j/3)-(18+3j)/37) < 1e-12
          and mm([[0, 1], [-1, 1]], [[12, -1], [1, 0]]) == [[1, 0], [-11, 1]], "(25+5i)/26")


def eleven_eta_series(n):
    """Pentagonal number expansion of q product (1-q^m)^2 (1-q^(11m))^2."""
    indices = {0: 1}
    k = 1
    while k*(3*k-1)//2 < n:
        for j in [k, -k]:
            i = j*(3*j-1)//2
            if i < n:
                indices[i] = (-1)**k
        k += 1
    pairs = Counter()
    for i, a in indices.items():
        for j, b in indices.items():
            if i+j < n:
                pairs[i+j] += a*b
    values = [0]*(n+1)
    for i, a in pairs.items():
        for j, b in pairs.items():
            if i+11*j < n:
                values[i+11*j+1] += a*b
    return values


def eleven_affine(p):
    return [sum((y*y+y-x**3+x*x+10*x+20) % p == 0 for y in range(p)) for x in range(p)]


def level_eleven_examples(check):
    check(761, mm([[5, 3], [0, 1]], [[1, -3], [0, 5]]) == [[5, 0], [0, 5]]
          and Q(5**2, 5**4) == Q(1, 25), "multiplier 1/25")
    check(762, (-6)**2-3**5 == -207 and Q(-6, 9)**2-3 == Q(-23, 9), "36−243=−207")
    a = eleven_eta_series(5445)
    check(763, [a[p] for p in (2, 3, 5, 7, 13, 17, 19)] == [-2, -1, 1, -2, 4, -2, 0]
          and all(p-sum(eleven_affine(p)) == a[p] for p in (2, 3, 5, 7, 13, 17, 19))
          and a[9] == -2, "affine counts are 0,2,2")
    check(764, abs(sum(cmath.exp(-2j*math.pi*b/2) for b in range(2))) < 1e-12
          and 2*a[5] == 2, "2 exp(−20π)")
    check(765, Q(a[25], 25)-Q(a[5], 5)**2 == Q(-1, 5), "−5/25=−1/5")
    check(766, [a[k] for k in (6, 9, 12, 20)] == [2, -2, -2, 2]
          and det([[1, 2], [3, 7]]) == 1, "R(20)=(1/2)(1/5)=1/10")
    check(767, Q(27, 9**2)*math.isqrt(9) == 1, "ratio is 27/81=1/3")
    check(768, [[pow(x, (p-1)//2, p) for x in [2, 3, 5]] for p in [73, 41]]
          == [[1, 1, 72], [1, 40, 1]], "3²⁰≡−1")
    check(769, [a[11**r] for r in (1, 2, 3)] == [1, 1, 1]
          and {x for x in range(11) if (x*x-3) % 11 == 0} == {5, 6}, "a₁₂₁=a₁₃₃₁=1")
    check(770, [a[n] for n in [132, 1452, 5445]] == [-2, -2, -2]
          and 9*5*11**2 == 5445, "−4 exp(−4π)/5445")


def oldvector_examples(check):
    a = eleven_eta_series(121)
    def shift(p, n):
        return a[n//p] if n % p == 0 else 0
    check(771, [a[i] for i in [1, 3, 6]] == [1, -1, 2]
          and [shift(3, i) for i in [1, 3, 6]] == [0, 1, -2], "(0,1,−2)")
    u = [[-1, 1], [-3, 0]]
    check(772, mv(u, [1, 2]) == [1, -3] and mv(mm(u, u), [1, 2]) == [-4, -3], "−4e−3g")
    swap = [[0, 1], [1, 0]]
    check(773, mm(swap, mm([[0, -1], [2, 2]], swap)) == [[2, 2], [-1, 0]]
          and det([[4, 1], [-8, 0]]) == 8, "(2,2),(−1,0)")
    check(774, [a[n]-(-1+1j)*shift(2, n) for n in [4, 6, 8]] == [2j, 1+1j, 2-2j],
          "β³=2−2i")
    check(775, all(a[n]-a[p]*shift(p, n)+p*shift(p*p, n) == (0 if n % p == 0 else a[n])
                   for n in range(1, 122) for p in [2, 3, 5, 7]), "4+2−6=0")
    gram = [[1, Q(-1, 4)], [Q(-1, 4), 1]]
    check(776, det(gram) == Q(15, 16) and mv(gram, [1, 4]) == [0, Q(15, 4)], "norm 15")

    def tensor_coeff(slots, degree):
        c = [1]
        for x in slots:
            c = multiply(c, [x**j for j in range(degree+1)], degree+1)
        return c[degree]
    t = (-1+1j*math.sqrt(11))/(2*math.sqrt(3))
    check(777, abs(tensor_coeff([t*t, 1, 1, t.conjugate()**2], 2)-13/9) < 1e-10
          and tensor_coeff([1]*4, 2) == 10, "tensor one is 13/9")
    check(778, [tensor_coeff([6, 2, 3, 1], n) for n in (1, 2, 3)] == [12, 97, 672], "15·40+6·12=672")
    check(779, [tensor_coeff([Q(1, 11), 1], j) for j in (1, 2)] == [Q(12, 11), Q(133, 121)]
          and tensor_coeff([Q(-1, 11), -1], 1) == Q(-12, 11), "133/121")
    z = -1+1j*math.sqrt(6)
    check(780, abs(z*z+5+2j*math.sqrt(6)) < 1e-12 and a[49] == -3
          and abs(tensor_coeff([z*z/7, 1, 1, z.conjugate()**2/7], 2)-58/49) < 1e-12, "58/49")


def satake_record_examples(check):
    from itertools import combinations
    h, g = [[3, 2], [0, 1]], [[1, 1], [0, 1]]
    check(781, [mm(x, y)[0][1] for x, y in [(g, h), (h, g)]] == [3, 5],
          "gh and hg are 3 and 5")
    swap = [[0, 1], [1, 0]]
    m = [[1, 0], [0, 5]]
    check(782, mv(m, [0, 1]) == [0, 5] and mv(mm(m, swap), [0, 1]) == [1, 0],
          "value goes from one to zero")
    order = sum((a*d-b*c) % 5 != 0 for a, b, c, d in product(range(5), repeat=4))
    check(783, order == 480 and order//6*sum(range(1, 7)) == 1680, "raw sum is 1680")
    check(784, all((r*r+1) % p != 0 for p in [3, 7] for r in range(p)) and (49**2-1)//48 == 50,
          "50 terms and the scalar is 7(i−1)")
    check(785, [3*(x+y) for x, y in [(2, Q(1, 2)), (Q(5, 2), 0)]] == [Q(15, 2)]*2,
          "Both first scalars are 15/2")

    def scalars(q, entries):
        n = len(entries)
        return [q**(j*(n-j)/2)*sum(math.prod(s) for s in combinations(entries, j))
                for j in range(1, n+1)]

    lines = [x for x in product(range(3), repeat=3) if next((z for z in x if z), None) == 1]
    check(786, len(lines) == 13 and sum(dot(v, w) % 3 == 0 for v, w in product(lines, repeat=2)) == 52
          and scalars(3, [1, 1, -1]) == [3, -3, -1], "totaling 52")
    check(787, scalars(2, [1, -1, 1, -1]) == [0, -8, 0, 1]
          and scalars(4, [1, 1, 1j, -1j]) == [16, 32, 16, 1], "scalars are 0, −8, 0, 1")
    masks = [[[(i < k <= j)*1 for j in range(3)] for i in range(3)] for k in (1, 2)]
    check(788, all(mm(m, m) == [[0]*3]*3 and sum(map(sum, m)) == 2 for m in masks)
          and 49 == 7**2, "At 49 the extra norm test passes")
    rows = [[True, False], [False, True]]
    check(789, all(map(any, zip(*rows))) and not any(map(all, rows))
          and scalars(1, [1, -1, -1]) == [-1, -1, 1], "sums are −1, −1, 1")
    check(790, scalars(4, [1, 1, -1j]) == [8-4j, 4-8j, -1j]
          and multiply([1, -2, 1], [1, 1j]) == [1, -2+1j, 1-2j, 1j],
          "8−4i, 4−8i, −i")


def symmetric_lift_examples(check):
    m = [[4, 2, 1], [4, 3, 2], [1, 1, 1]]
    check(791, sum(m[k][k] for k in range(3)) == 8
          and sum(m[0][j]*(m[1][(j+1) % 3]*m[2][(j+2) % 3]-m[1][(j+2) % 3]*m[2][(j+1) % 3])
                  for j in range(3)) == 1, "(4,4,1),(2,3,1),(1,2,1)")
    def denom(zs):
        poly = [1]
        for z in zs:
            poly = multiply(poly, [1, -z])
        return poly
    check(792, denom([4, -4, 4]) == [1, -4, -16, 64], "quadratic coefficient −16")
    z = [1, 1j, -1]
    check(793, math.prod(z) == -1j and sum(z) == 1j and [x/1j for x in z] == [-1j, 1, 1j],
          "product −i")
    z = [x*x/5 for x in (2-1j, -2-1j)] + [-1]
    check(794, all(abs(v-w) < 1e-10 for v, w in zip(denom(z), [1, -0.2, -0.2, 1])),
          "1−X/5−X²/5+X³")
    check(795, abs((((1+2j)/(2+1j))**3).real+44/125) < 1e-12
          and sum([1j, -1j]) == 0, "real part −44/125")
    d, s = [[1, 0], [0, -1]], [[0, 3], [2, 0]]
    check(796, mm(d, mm(s, d)) == [[0, -3], [-2, 0]]
          and 4+1+Q(1, 4) == Q(21, 4), "21/4")
    check(797, [a*b for a, b in zip([0, 2, -3], [-1, -1, 1])] == [0, -2, -3],
          "change from 2 to −2")
    check(798, 7-sum(eleven_affine(7)) == -2 and ap(7) == 0 and [(-2)**2-7, 0-7] == [-3, -7],
          "−3,−3 and the second gives −7,−7")
    a = 13-sum((y*y-x*(x-1)*(x-2)) % 13 == 0 for x in range(13) for y in range(13))
    check(799, a == 6 and (a*a-26)**2-169 == 23**2-2*299 == -69, "529−598=−69")
    values = eleven_eta_series(37)
    common = (3, 5, 7, 13, 17, 19, 23, 29, 31, 37)
    check(800, all(values[p] == p-sum(eleven_affine(p)) for p in common)
          and [(values[p], ap(p)) for p in (17, 19, 37)] == [(-2, 2), (0, 0), (3, -2)]
          and denom([-1, 1, -1]) == [1, 1, -1, -1] and 19**2+19+1 == 381, "381,381,1")


def intermediate_lattice_examples(check):
    check(801, 6*pow(4, -1, 7) % 7 == 5 and (49**2-1)//48-(7**2-1)//6 == 42, "50−8=42")
    check(802, [(a*3+b) % 7 for a, b in [(3, 0), (1, 4)]] == [2, 0]
          and 2*pow(3, -1, 7) % 7 == 3, "(2,3+t)")
    def shift(x):
        return (0, 0, 0)+x[:3]
    w = [(1, 0, 0, 0, 0, 1), (0, 1, 0, 0, 0, 0),
         (0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 1, 0)]
    check(803, list(map(shift, w[:2])) == w[2:] and not any(x[2] for x in w)
          and shift((0, 0, 1, 0, 0, 0)) == (0, 0, 0, 0, 0, 1), "quotient operator has rank one")
    check(804, [v % 3 for v in multiply([1, 1], [2, 1], 2)] == [2, 0]
          and (9**4-9**2)//(9**2-9) == 90, "9×10=90")
    def square_free_mod(a, b, c, d, p):
        m = [[a, b], [c, d]]
        return all(v % p == 0 for row in mm(m, m) for v in row)
    check(805, [b for b in range(5) if square_free_mod(2, b, 1, 3, 5)] == [1],
          "square has diagonal 4+b and b+9, so b=1")
    check(806, sum(square_free_mod(*v, 3) for v in product(range(3), repeat=4)) == 9
          and sum((a+d) % 3 == 0 for a, b, c, d in product(range(3), repeat=4)) == 27,
          "cuts this to 27")
    check(807, [[v % 5 for v in row] for row in mm([[3], [6]], [[-2, 1]])] == [[4, 3], [3, 1]]
          and square_free_mod(4, 3, 3, 1, 5), "rows (4,3),(3,1)")
    check(808, all(k-(2+k) == -2 for k in range(-3, 5)), "3−5=−2")
    check(809, (9**4-9**2)//(9**2-9) == 90 == 10**2-10, "9²+9=90")
    check(810, (16**4-16**2)//(16**2-16)+1 == 273 and 17**2-273 == 16
          and 16**3 == 4096 and 16**4 == 65536, "289 chains and 273 endpoints")


def geometric_satake_examples(check):
    check(811, multiply([1, 0, 1], multiply([1, 0, 1], [1, 0, 1])) == [1, 0, 3, 0, 3, 0, 1],
          "1+3u²+3u⁴+u⁶")
    def local(p):
        def boundary(i):
            return int(1 <= i <= 3 and (1+(-1)**i) % p != 0)
        return [j+1 for j in range(1, 4) if 1-boundary(j)-boundary(j+1)]
    check(812, local(3) == [4] and local(2) == [2, 3, 4], "Z/2 in degree two")
    check(813, [j-2 for j in local(2)] == [0, 1, 2], "costalk occupies 0,1,2")
    check(814, [2*i-3 for i in range(3)] == [-3, -1, 1] and 2*2 > 3, "−3,−1,1")
    b = [[-2, 1], [1, -2]]
    check(815, det(b) == 3 and mv(b, [Q(-2, 3), Q(-1, 3)]) == [1, 0],
          "a=−2/3 and b=−1/3")
    check(816, Counter([0, 2, 4]+[2]*2) == {0: 1, 2: 3, 4: 1}, "1+3u²+u⁴")
    check(817, [[a+b, (a+b)**2-a*b, a*b] for a, b in ((3, 2), (6, 4))]
          == [[5, 19, 6], [10, 76, 24]], "10,76,24")
    check(818, [(a-b+1, a+b) for a, b in [(4, 2), (3, 3)]] == [(3, 6), (1, 6)],
          "central exponents are six")
    check(819, all((-1)**(i*j+i*k) == 1 and (-1)**(i*j+i*k+j*k) == -1
                   for i, j, k in product((-1, 1), repeat=3)), "Crossing two slots contributes (−1)²=1")
    check(820, 9*(2**2-2+1)-2*(-1) == 29 and 29+10*(-2) == 3**2, "C=9−10(−2)=29")


def three_step_examples(check):
    def full(q, d):
        return math.prod((q**i-1)//(q-1) for i in range(1, d+1))
    check(821, full(3, 3) == 52, "52 flags")
    check(822, 2*full(7, 2)-1 == 15, "15 points, so deletion leaves 14")
    check(823, (4**6-4**4)//(4**3-4**2)+9*5 == 125 and 2**3+9*2 == 26, "H₃=26")
    check(824, 2**3-2*(1+1) == 4 and mv([[0, 1], [1, 0]], [1, -1]) == [-1, 1],
          "four remain for IC")
    check(825, [Q(2, 4)]*2 == [Q(1, 2)]*2 and dot([1, 1], [1, -1]) == 0,
          "half the insertion")
    paths = Counter({(0, 0): 1})
    for _ in range(6):
        updated = Counter()
        for (a, b), mult in paths.items():
            updated[a+1, b] += mult
            if a > b:
                updated[a, b+1] += mult
        paths = updated
    check(826, [paths[6-i, i] for i in range(4)] == [1, 5, 9, 5], "1,5,9,5")
    s, t = [[-1, 1], [0, 1]], [[1, 0], [1, -1]]
    check(827, mm(s, mm(t, s)) == [[0, -1], [-1, 0]] and det(mm(s, t)) == 1,
          "columns (0,−1),(−1,0)")
    check(828, full(2, 4) == 315 and sum(range(4)) == 6, "15×7×3×1=315")
    check(829, Q(-1, 6)*2 == Q(-1, 3) and math.prod([2, -1, 3]) == -6,
          "output −D/3")
    check(830, full(5, 3) == 186 and sum(i == j for i, j, k in product(range(3), repeat=3)) == 9,
          "1,11,186")


def secant_examples(check):
    axes = ([-2, 4, 2], [-2, 6, 0], [-2, 1, -3])
    entries = [math.prod(vals)//4 for vals in product(*axes)]
    check(831, [entries[14], entries[25]] == [-18, 0], "4·6·(−3)/4=−18")
    cases = [(2, 3, 4), (2, 2, 5)]
    check(832, [math.ceil(math.prod(t)/(sum(t)-2)) for t in cases] == [4, 3] and
          [min(i*j, k) for i, j, k in cases] == [4, 4], "generic 5 by 4 unfolding forces four")
    check(833, mm([[1, -1], [0, 1]], [[3, 4], [0, 3]]) == [[3, 1], [0, 3]],
          "ordinary rank is three and border rank two")

    def support(word):
        return {''.join(v) for v in product("123", repeat=3) if sum(x != y for x, y in zip(v, word)) <= 1}
    check(834, support("231") == set("231 131 331 211 221 232 233".split()), "211,221,232,233")
    check(835, len(support("111") | support("122") | support("333")) == 19 and
          len(set().union(*(support(x*3) for x in "123"))) == 21, "lower bound of 19")
    check(836, mv([[Q(1, 3), -Q(1, 3), 0], [0, Q(1, 2), 0], [0, 0, -1]], [5, 2, -1]) == [1, 1, 1],
          "coefficients are 3,2,−1")
    cycle = "123 132 312 321 231 213".split()
    cells = [[0, 2, -1][int(w[0])-1] + [0, 1, 3][int(w[2])-1] for w in cycle]
    check(837, cells == [3, 1, 0, -1, 2, 5] and sum(cells[::2]) == sum(cells[1::2]), "h = 5")

    def sign(word):
        return 0 if word not in cycle else (-1)**cycle.index(word)
    swap = str.maketrans("12", "21")
    check(838, [(sign(w), sign(w[0].translate(swap) + w[1:])) for w in ["113", "123"]] == [(0, -1), (1, 0)],
          "D(213) = −1")
    check(839, any(map(sign, support("112"))) and not any(map(sign, support("111"))),
          "rank remains 26")
    values = dict(zip(cycle, (2, 0, 3, 3, 0, 4)))
    check(840, sum(Q(sign(w)*v, int(w[0])) for w, v in values.items()) == 0 and
          sign("213") == -1 and "213" in support("233"), "h = 3 works")


def determinant_tensor_examples(check):
    m = [[0, 3, -2], [-3, 0, 1], [2, -1, 0]]
    check(841, mv(m, [1, 2, 3]) == [0]*3 and det([r[:2] for r in m[:2]]) % 5 == 4, "9 ≡ 4")
    factors = [[0, -1, 0, -1, 1], [1, 0, -1, 1, 0], [1, -1, 0, 0, 0]]
    check(842, mv(list(zip(*factors)), [1, 2, -1]) == [1, 0, -2, 1, 1], "1,0,−2,1,1")
    check(843, det([[0, 1], [-1, 0]]) == 1 and Q(3, 3) == Q(5, 5), "coordinates 3 and 5")

    def product_form(x, y):
        return tuple((x[i]*y[j] + (x[j]*y[i] if i != j else 0)) % 2
                     for i in range(3) for j in range(i, 3))
    nonzero = list(product(range(2), repeat=3))[1:]
    counts = Counter(product_form(x, y) for x in nonzero for y in nonzero)
    check(844, counts[(0, 0, 1, 0, 1, 0)] == 2 and counts[(1, 0, 0, 1, 0, 0)] == 1, "13 and 23")
    check(845, len({tuple(sorted((i, j))) for i in [1, 2] for j in [1, 2, 3] if i != j}) == 3,
          "rank is three")
    x = [[0, 1, 2], [3, 4, 0], [0, -1, 5]]
    result = [[(trace(x) if i == j else 0)-x[j][i] for j in range(3)] for i in range(3)]
    check(846, result == [[9, -3, 0], [-1, 5, 1], [-2, 0, 4]] and trace(result) == 18,
          "9,−3,0")
    check(847, [(3-i) % 3 for i in [2, 0, 1]] == [1, 0, 2] and (1+2) % 2 == 1,
          "unique solution is diagonal (2,0,1)")
    check(848, [-2*(-6*t)**3 for t in (1, Q(1, 6))] == [432, 2], "(−6)³·(−2) = 432")
    terms = ["123", "231", "312"]
    swaps = [str.maketrans(x[:2], x[1::-1]) for x in map(''.join, zip(*terms))]
    check(849, [''.join(t.translate(s) for t, s in zip(word, swaps)) for word in terms]
          == ["231", "123", "312"], "fixing 312")
    coefficients = Counter()
    for u, v in product([-1, 1], repeat=2):
        for word in product(range(3), repeat=3):
            coefficients[word] += u*v*math.prod([1, u, v][k] for k in word)
    check(850, (-2)**3*(1-(-2)**3) == -72 and
          all(c == 4*(len(set(w)) == 3) for w, c in coefficients.items()), "value is −72")


def placement_examples(check):
    tests = [[int(i != j) for j in range(3)] for i in range(3)]
    check(851, sum(tests[0][i]*tests[1][(i+1)%3]*tests[2][(i+2)%3] -
                   tests[0][i]*tests[1][(i+2)%3]*tests[2][(i+1)%3] for i in range(3)) == 2 and
          det([r[:2] for r in tests[:2]]) == -1, "three and two")
    rows = [tuple(int(i % 15 == j % 15) for j in range(30)) for i in range(30)]
    check(852, len(set(rows)) == 15 and sum(map(sum, rows)) == 60, "rank 15 and squared norm 60")
    labels = [([-1, 1, 5], 2), ([0, 1], 4), ([1, 3], 3)]
    check(853, math.prod(d for t in range(-1, 5) for sites, d in labels
                         if min(sites) <= t < max(sites)) == 2**8*3**2, "8 + 2 log₂ 3")
    points = [(0, 0), (3, 0), (0, 4)]
    lengths = [math.dist(points[i-1], p) for i, p in enumerate(points)]
    check(854, sum(lengths) == 12 and max(u-10 for u, v in points) == -7, "range integral 24")
    check(855, sum(lengths) + lengths[2] == 17 and 3+5+8 == 16, "34/√(2π)")
    check(856, (4+1)*(16+1) == 85 > 2**6 >= 2*(16+1), "log₂ 85")
    check(857, 2+3 < 2*max(2, 3) and math.isclose(3*math.log(2+3), math.log(125)), "3 ln 5")
    check(858, math.hypot(3, 4) == 5 and math.dist((2, 1), (2, 3)) == 2, "5 ln 3 + 2 ln 4")
    check(859, math.gcd(3, 6, 18) == 3 and math.gcd(3+6, 18) == 9 and sum([3, 6, 18]) == 27,
          "cost 2 ln 3")
    check(860, 16*4**2 == 2**8 < 17*5**2 == 425 < 2**9 and 16**2 == 2**8, "log₂ 425")


def two_error_examples(check):
    check(861, Q(12*9, 9)-4 == 8 and 3*Q(9, 4) <= 8 and Q(8, 12) == Q(2, 3), "8/12 = 2/3")
    half = [[Q(1, 2)]*2]*2
    check(862, sum(x*x for row in half for x in row) == 1 and det(half) == 0 and
          math.ceil(13-Q(13, 4)) == 10, "minimum is ten")
    check(863, Q(1, 4)**3 * 4**2 == Q(2)**(2*2-2*3) == Q(1, 4), "bound is 1/4")
    check(864, (Q(3, 2))**4 == Q(81, 16) and (1+1)**4 == 2**4, "(3/2)⁴ = 81/16")
    check(865, math.log2(1+math.sqrt(.5/.5)) == 1 and
          all(abs(1-2*i) >= 1 for i in range(-5, 6)), "q − L = 0")
    check(866, 8 < Q(7, 4)**4 < 16 and
          math.ceil(Q(41, 4)) == math.ceil(Q(21, 2)) == 11, "21/2, still eleven")
    check(867, det([[1, 16], [Q(1, 16), 1]]) == 0 and
          3*Q(1, 16)**2/6 == Q(1, 512), "1/512")
    check(868, sum(8**(2*(3+j-i)) for i in range(4) for j in range(i)) == 12417 and
          sum(Q(4)**(j-i) for i in range(4) for j in range(i))/4 == Q(57, 256), "12417")
    check(869, all(2**n < 1+2**n < 2**(n+1) and 8**n > 2**(2*n-1)*(1+2**n)
                   for n in range(1, 41)), "at least two bits per copy")
    check(870, 2**2 > 3 and 2**3 < 3**2 and math.ceil(6*(2-math.log(2, 3))) == 9 and
          det([[1, 3], [Q(1, 3), 1]]) == 0, "forcing R ≥ 9")


def prime_order_examples(check):
    a, b = [6, 12, 0], [0, 18, 18]
    minors = [a[i]*b[j]-a[j]*b[i] for i in range(3) for j in range(i+1, 3)]
    check(871, [math.gcd(*a, *b), math.gcd(*minors)] == [6, 108], "Smith factors 6 and 18")
    check(872, 3/(1+Q(1, 2)+Q(1, 4))*3 == Q(36, 7) and 3**2+6**2+12**2 == 189, "ln(36/7)")
    check(873, sum(j*Q(1, 3)**j for j in range(3))/sum(Q(1, 3)**j for j in range(3)) == Q(5, 13)
          and (1+0+1)*Q(1, 3) == Q(2, 3), "(5/13) ln 3")
    check(874, evaluate([2, 1, 2], Q(1, 6)) == Q(5)*4/9 and
          evaluate([1, 0, 2], Q(1, 2)) == evaluate([0, 3], Q(1, 2)), "20/9 = 2 + 2/9")
    x = Q(1, 2)**8
    check(875, all(1 < (sum(x**j for j in [1, 1, 4, 4, n])/(2*x)-1)/x**3 < Q(101, 100)
                   for n in (5, 7)), "next order is four")
    check(876, sorted(i+j for i in [0, 2] for j in [0, 1]) == [0, 1, 2, 3] and
          Q(1+Q(1, 3), 2)*Q(1+Q(1, 9), 2) == Q(10, 27), "ln(27/10)")
    check(877, ((1+3*Q(1, 9))/4)**2 == Q(1, 9), "rank sixteen and loss 2 ln 3")
    c = [[1, 1], [1, -1]]
    check(878, dot(*c) == 0 and abs(det(c)) == 2 and Q(4, 3)**2 < 2, "ln(4/3)")
    check(879, (Q(3)/sum(Q(1, 3)**j for j in range(3)))**2 > Q(3)/sum(
        Q(1, 9)**j for j in range(3)) == Q(243, 91), "ln(243/91)")
    check(880, 1+6**2+18**2 == 361 and Q(3, 2)*Q(27, 13) == Q(81, 26), "ln(81/26)")


def simultaneous_law_examples(check):
    check(881, math.isclose((8-4*math.sqrt(3))*(8+4*math.sqrt(3)), 16) and
          math.isclose((2+math.sqrt(3))*(2-math.sqrt(3)), 1), "3 ln 2")
    check(882, [x for x in range(5) if (x**3-2) % 5 == 0] == [3] and
          (3**3-2)**2 == 625 and 6*Q(2, 3) == 4, "25³/25 = 625")
    weights = [Q(1, 2), Q(1, 3), Q(1, 6)]
    check(883, dot(weights, [0, 3, 6]) == 2 and dot(weights, [-1, 3, 6]) == Q(3, 2),
          "mean is 3/2")
    check(884, min(j for j in range(1, 15) if Q(1, j) <= Q(1, 5)) == 5 and
          all(Q(1, j) > 0 for j in range(1, 15)), "from j = 5")
    check(885, (Q(2)/(1+Q(1, 4)))**4 == Q(8, 5)**4 and (Q(3, 2))**8 > Q(5, 4)**4, "4 ln(8/5)")
    check(886, dot([Q(1, 3), Q(2, 3)], [12, 3]) == 6 and
          dot([Q(2, 3), Q(1, 3)], [3, 6]) == 4, "position six")
    check(887, math.prod([1, 6, 18, 54]) == 2**3*3**6 and
          sum(d % 3 == 0 for d in [1, 6, 18, 54]) == 3, "(3 ln 2 + 6 ln 3)/4")
    check(888, sum(abs(x-y) for x, y in product([1, 5], repeat=2))/4 == 2, "0,4,−4,0")
    def records(c, norm2):
        d = c.conjugate()
        rows = [[1, c-1], [1+d, c-1-d]]
        return (list(map(sum, rows)) == [c, c] and det(rows) == -c*d and
                sum((z*z.conjugate()).real for row in rows for z in row) == norm2)
    check(889, records(2+1j, 18) and Q(5, 3)*3 == 5, "(ln 180)/2")
    check(890, records(3+2j, 46) and Q(13, 7)*7 == 13, "ln(26·46)")


def three_leg_examples(check):
    words = list(permutations(range(3)))
    check(891, all(len({a[j] for a in words}) == 3 for j in range(3)) and
          len({(a[0], b[0]) for a in words for b in words}) == 9, "5 ln 9")
    check(892, [2**b*8**(6-b) for b in [1, 4]] == [2**16, 2**10], "16 and 4 + 2·3 = 10")
    y = [[1, 3, 0], [0, 2, 0], [0, 0, 4]]
    x = [[Q(5, 2), 0, 0], [-3, Q(3, 2), 0], [0, 0, Q(-1, 2)]]
    trace = sum(x[i][i] for i in range(3))
    check(893, [[trace*(i == j)-x[j][i] for j in range(3)] for i in range(3)] == y, "5/2,3/2,−1/2")
    check(894, 80 > (8+Q(1, 2))**2 == Q(289, 4), "80 > 289/4")
    check(895, [sum([u, (u+v) % 2, v]) for u, v in product(range(2), repeat=2)] == [0, 2, 2, 2],
          "0,2,2,2")
    def words_from(b):
        return [sum((6-i-j)*10**k for k, (i, j) in enumerate(zip(v[::-1], b[::-1])))
                for v in product(range(1, 4), repeat=2) if all(i != j for i, j in zip(v, b))]
    check(896, words_from((2, 3)) == [32, 31, 12, 11], "31 − 11")
    check(897, [math.ceil(3**n/2) for n in [2, 4, 8]] == [5, 41, 3281], "at least 41")
    check(898, math.gcd(12, 18)**2 == 36 and 3*(12**2+18**2) == 1404, "ln 1404")
    check(899, math.dist((-3, 0), (0, 4)) == 5 and (5+5+6)/2 == 8, "8 ln 3")
    check(900, (7**3-1)*(7+1)//(7-1) == 456 and (2**4*7**2) == 28**2 and
          math.hypot(2, 3) < math.hypot(4, 3) == 5 < 6, "57·8 = 456")


def return_inventory_examples(check):
    def mul25(x, y):
        a, b = x
        c, d = y
        return ((a*c+2*b*d) % 5, (a*d+b*c) % 5)

    elements = list(product(range(5), repeat=2))
    squares = Counter(mul25(y, y) for y in elements)
    rows = Counter()
    for x in elements:
        cube = mul25(mul25(x, x), x)
        rhs = tuple((u-v) % 5 for u, v in zip(cube, x, strict=True))
        rows[x[1]] += squares[rhs]
    check(901, [rows[b] for b in range(5)] == [7, 8, 4, 4, 8] and
          (rows.total()-rows[0])//2 == 12, "24 points make twelve circles")
    traces = [2, -2]
    for _ in range(5):
        traces.append(-2*traces[-1]-5*traces[-2])
    counts = [5**n+1-t for n, t in enumerate(traces)]
    check(902, counts[6]-counts[3]-counts[2]+counts[1] == 2544*6, "15264 = 6·2544")
    check(903, math.isclose(3*math.log(4), math.log(2**6)), "Each circumference is 6 ln 2")
    check(904, [(math.gcd(6, r), math.lcm(6, r)) for r in (4, 3)] == [(2, 12), (3, 6)] and
          all(math.lcm(2, r)*math.gcd(2, r) == 2*r for r in range(1, 9)), "72 ln 5 and 96 ln 5")
    check(905, [next(i for i, c in enumerate([0, a-1, 0, 1]) if c % 3) for a in (1, 2)]
          == [3, 1], "giving length three")
    check(906, counts[2] == 32 and 7**2+1-((-4)**2-14) == 48, "18 new pairs")
    check(907, [2*(10-n)**2-8*9 for n in [16, 17]] == [0, 26], "square is 26")
    check(908, mv([[1, 0, 0, 0], [0, 1, 1, 0]], [0, 1, -1, 0]) == [0, 0] and
          mv([[1, 0, 0, 0], [0, 1, 1, 0]], [0, 0, 0, 1]) == [0, 0], "basis x − y, xy")
    check(909, Q(4, 4)+Q(7, 2)+20 == Q(49, 2) and dot([1, 2, 3, 6], [8, 12, 32, 2544])
          == counts[6], "98 ln 3")
    check(910, 3**6+1+2*3**3 == 4+2*6+3*8+6*124 == 784, "6·124) ln 3 = 784 ln 3")


def local_frequency_examples(check):
    height = math.pi / math.log(9)
    check(911, abs(1+3*9**(-.5-1j*height)) < 1e-13 and abs(1+9**(1j*height)) < 1e-13,
          "±π/ln 9")
    check(912, [k for k in range(1, 10) if abs(1+2**(-1j*k*math.pi/math.log(2))) < 1e-12
                and abs(1-4**(-1j*k*math.pi/math.log(2))) < 1e-12] == [1, 3, 5, 7, 9],
          "odd heights have order two")
    roots = [cmath.exp(1j*(math.pi/2+2*k*math.pi)/6) for k in range(6)]
    check(913, all(abs(sum(z**n for z in roots)-tr) < 1e-12
                   for n, tr in [(3, 0), (6, 6j), (12, -6), (24, 6)]), "0, 6i, −6 and 6")
    check(914, sum(max(0, 1-Q(2*abs(i), 3)) for i in range(-3, 4))-Q(3, 2) == Q(1, 6)
          and math.isclose(sum(1/j**2 for j in range(1, 20000, 2)), math.pi**2/8, abs_tol=.00003),
          "that sum is π²/8")
    check(915, dot([-1, 1, -1], [1, 3, 1]) == 1 and dot([-1, 1, -1], [0, 0, 2]) == -2,
          "0 − 0 − 2 = −2")
    check(916, multiply([1, -1], [1, 1]) == [1, 0, -1] and
          abs(49**(1j*math.pi/math.log(7))-1) < 1e-13, "1 − 49⁻ˢ")
    sign = lambda n: 1 if n % 4 == 1 else -1
    check(917, (-21*pow(5, -1, 4)) % 4 == 3 and
          -sign(3)*sign(7)*sign(5)*sign(-21*pow(5, -1, 4)) == 1, "−21/5 is three")
    check(918, [3**k % 7 for k in range(6)] == [1, 3, 2, 6, 4, 5] and 3**4 % 7 == 11 % 7,
          "coefficients are ω and ω²")
    r = lambda h: (2+h) / h**2
    check(919, math.isclose(r(5e-8)/r(1e-7), 4, abs_tol=.000001) and -2+1 == -1,
          "ratio tends to four")
    check(920, multiply([1, -2, 1], [1, 1, 1]) == multiply([1, -1], [1, 0, 0, -1]) and
          -1+2 == 1, "order −1 becomes +1")


def cubic_plane_examples(check):
    def roots(n):
        return [x for x in range(n) if (x**3-x-1) % n == 0]

    check(921, roots(59) == [4, 13, 42] and roots(7) == [5] and
          4*13+4*42+13*42 == 766, "766 = 13·59 − 1")
    check(922, -4*(-3)**3-27 == 81 and all(n**3-3*n+1 != 0 for n in (-1, 1)),
          "108 − 27 = 81")
    powers = [2]
    for _ in range(3):
        # Bit i is the coefficient of X^i. Reduce by X^3 + X + 1.
        z = sum(1 << (2*i) for i in range(3) if powers[-1] & (1 << i))
        while z >= 8:
            z ^= 0b1011 << (z.bit_length()-4)
        powers.append(z)
    check(923, not roots(2) and powers == [2, 4, 6, 2], "a², a² + a and a")
    r = [[-1, -1], [1, 0]]
    s = [[0, 1], [1, 0]]
    check(924, mm(r, mm(r, r)) == mm(s, s) == [[1, 0], [0, 1]] and
          mm(s, mm(r, s)) == mm(r, r), "trace −1 and determinant one")
    w = cmath.exp(2j*math.pi/3)
    check(925, abs(w**-1-w**2) < 1e-12 and abs(w-w**-1) > 1, "ω² and ω")
    check(926, 23**3 == 23*23**2 and 20 == 2**2*5 and
          all((n*n-n-1) % 2 for n in (0, 1)), "field discriminant is five")
    check(927, roots(23) == [3, 10] and roots(529) == [348] and
          sum(x*x % 529 == 0 for x in range(529)) == 23, "3 + 23·15 = 348")
    check(928, mv(s, [1, 1]) == [1, 1] and mv(s, [1, -1]) == [-1, 1]
          and multiply([1, -1], [1, -1]) == [1, -2, 1], "fixed plane has dimension two")
    check(929, multiply([1, 1, 1], [1, -1, 0, 1, -1, 0], 6) == [1, 0, 0, 0, 0, 0],
          "1 − T + T³ − T⁴")
    check(930, [len(roots(p)) for p in (7, 59, 23)] == [1, 3, 2] and
          [x % 23 for x in multiply([-3, 1], multiply([-10, 1], [-10, 1]))] == [22, 22, 0, 1],
          "1 − T and ramified")


def weight_one_examples(check):
    def counts(n):
        return [sum((d*x+y)**2+23*y*y == s*n for x in range(-12, 13)
                    for y in range(-6, 7)) for d, s in [(2, 4), (4, 8)]]

    def norm(x, y):
        return x*x+x*y+6*y*y

    check(931, counts(13) == [0, 2] and counts(6) == [4, 2], "b₆ = (4 − 2)/2 = 1")
    check(932, norm(4, 1) == 26 and counts(4)[0] == 2 and
          counts(2)[0] == counts(3)[0] == 0, "4 + τ the norm is 26")
    check(933, math.floor(2*math.sqrt(23)/math.pi) == 3 and norm(2, -1) == 8 and
          (2-4) % 3 == 1 and 4*3**4 == 324, "A³ = (2 − τ)")
    check(934, norm(-1, 2) == 23 and math.prod([2, 3, 1]) == math.prod([3, 1, 2]) == 6,
          "3·2·1 = 6")
    check(935, norm(-5, 4) == 101 and norm(-8, 1) == 62 and counts(31) == [0, 2] and
          counts(59) == [4, 0], "49 − 14 + 24 = 59")
    check(936, counts(23) == counts(25) == [2, 0] and counts(59) == [4, 0],
          "two solutions are (−1,2) and (1,−2)")
    check(937, counts(12) == [4, 4] and counts(26) == [4, 2] and
          [dot([1, -1], counts(i))//2 for i in [2, 4, 8, 16]] == [-1, 0, 1, -1], "b₂₆ = 1")
    check(938, [(p+1)//12 for p in [23, 47]] == [2, 4] and
          [counts(i) for i in (1, 2)] == [[2, 0], [0, 2]], "bound is four")
    check(939, 59 % 23 == 13 and [sum((x**3-x-1) % p == 0 for x in range(p))
                                   for p in (13, 59)] == [0, 3], "different root counts")
    a = [dot([1, -1], counts(p))//2 for p in (31, 101, 5, 23)]
    check(940, a == [-1, 2, 0, 1] and
          [b*b-e for b, e in zip(a, [1, 1, -1, 0], strict=True)] == [0, 3, 1, 1],
          "square coefficient three")


def cubic_tensor_examples(check):
    j = [[-1, -2], [2, 1]]
    s = [[0, 1], [1, 0]]
    check(941, mm(j, j) == [[-3, 0], [0, -3]] and
          mm(s, mm(j, s)) == [[1, 2], [-2, -1]], "J(u + v) = −3u + 3v")
    check(942, [sum((sum(g[i] == i for i in range(3))-1)**m for g in permutations(range(3)))//6
                for m in (2, 3, 4)] == [1, 1, 3], "(16 + 2)/6 = 3")
    x, y = [1, 1, -2], [1, -1, 0]
    check(943, dot(x, y) == 0 and [a*b for a, b in zip(x, y)] == y and
          x[0]*y[1]-x[1]*y[0] == -2, "B = 0, W = −2")
    check(944, [sum(math.prod(t) == 1 for t in product((1, -1), repeat=m))
                for m in range(2, 5)] == [2, 4, 8], "1 + 6 + 1 = 8")
    check(945, multiply([1, -1], [1, 1, 1]) == [1, 0, 0, -1] and
          [6//math.lcm(*t) for t in [(1, 1, 1), (1, 2), (3,)]] == [6, 3, 2],
          "Z_L ζ² = Z_K Z_M²")
    # Write the functions as exponent vectors in the order zeta_Q, Z_K, Z_M.
    check(946, [dot(v, [-1]*3) for v in [(-1, 0, 1), (-1, 1, 1), (-2, 1, 2), (-2, 0, 2)]]
          == [0, -1, -1, 0], "regular and nonzero at one with value 1/b")
    check(947, dot([1, 3, 2], [3, -1, 0]) == 0 and dot([1, 3, 2], [3, 1, 0]) == 6,
          "swap traces are 1 and −1")
    check(948, all(sorted((a+b) % 6 for a, b in product(cs, repeat=2)) == sorted([0, sign]+cs)
                   for cs, sign in [([0, 0], 0), ([0, 3], 3), ([2, 4], 0)]), "ω²,1,1,ω")
    check(949, [sum(i == g[i] for i in range(3)) for g in [(1, 2, 0), (2, 0, 1)]] == [0, 0]
          and len(set(permutations(range(3)))) == 6, "two invariant eigenlines")
    check(950, [(-next(i for i in range(6) if 3**i % 7 == p % 7)) % 3 for p in (5, 23)] == [1, 1]
          and all(math.comb(7, j) % 7 == 0 for j in range(1, 7)), "four roots are ω,ω,−ω,−ω")


def dictionary_examples(check):
    w = cmath.exp(2j*math.pi/3)
    powers = [pow(3, j, 7) for j in range(6)]
    check(951, abs(w**(-powers.index(5))-w) < 1e-12 and abs(w**(-powers.index(3))-w**2) < 1e-12,
          "twisting the original by sign gives −ω")
    check(952, Q(6**2-2*13, 13) == Q(10, 13) and (-1+2j)**2+(-1-2j)**2 == -6, "10/13")
    weights = [0, -2, -2]
    ranks = [sum(i <= -j for i in weights) for j in range(4)]
    check(953, ranks == [3, 2, 2, 0] and [2+2*i for i in weights] == [2, -2, -2], "drops are 1,0,2")
    check(954, (1j**2*(0+1+1-1), (5-1)//2) == (-1, 2), "two positive and three negative")
    # Each row gives N=0, trivial degree-zero action, and proposed sphericity.
    cases = [(False, True, True), (True, False, False), (True, True, True)]
    check(955, [(a and b) == c for a, b, c in cases] == [False, True, True] and
          [a and b for a, b, c in cases] == [False, False, True], "Five fails the equivalence")
    check(956, multiply([1, 1j], multiply([1, 1j], [1, -1j])) == [1, 1j, 1, 1j] and
          multiply([1, 0, -1], [1, 0, -1])[2] * 2**4 == -32, "1,0,−32,0,1")
    adj = [[int(i != j) for i in range(3)] for j in range(3)]
    x = [4, 1, -2]
    check(957, [Q(a+b, 3) for a, b in zip(x, mv(adj, x))] == [1]*3 and
          mv(adj, [1, -1, 0]) == [-1, 1, 0], "vector becomes (1,1,1)")
    check(958, [j for j in range(-5, 6) if Q(1, 3)**3 < Q(1, 3)**j <= 1] == [0, 1, 2] and
          2-Q(3, 2) == Q(1, 2), "j = 0,1,2 are admitted")
    check(959, all(mv([[1, 0], [0, 1]], t) == list(t) for t in product(range(3), repeat=2)) and
          {tuple(mv([[0, 1], [0, 0]], t)) for t in product(range(2), repeat=2)}
          == {(0, 0), (1, 0)}, "nilpotent ranks differ")
    check(960, Q(-6, 5)*5 == -6 and (4-2*5, 5**2) == (-6, 25) and
          not [k for k in range(13) if (k**3-k-1) % 13 == 0], "giving −6 and one")


def monodromy_examples(check):
    a = [[1, 0], [0, Q(1, 11)]]
    n = [[0, 1], [0, 0]]
    check(961, mm(a, n) == [[11*v for v in row] for row in mm(n, a)] and
          sorted(i for i in range(11) if (i*i-3) % 11 == 0) == [5, 6], "slopes ±5")
    # Add the trivial line, then compute the dimensions by counting vectors over F3.
    x = list(product(range(3), repeat=3))
    check(962, len({(j, 0, 0) for i, j, k in x}) == 3 and sum(j == 0 for i, j, k in x) == 9,
          "kernel spanned by e and h")
    check(963, [Q(11)**(3*(-1-j)//2) for j in (-1, 1)] == [1, Q(1, 1331)] and
          [Q(11)**(-3-j) for j in (-1, 1)] == [Q(1, 121), Q(1, 14641)], "1 and 1/1331")
    top = [0, 0, 0, 0, 1]
    for _ in range(4):
        top = [i*v for i, v in enumerate(top) if i]
    check(964, top == [24] and [(-1)**j for j in (3, 4)] == [-1, 1], "4! = 24")
    check(965, [3+1-2*s for s in (0, 1)] == [4, 2] and sum(h-1 for h in [4, 2]) == 4,
          "total rank four")
    check(966, math.comb(11, 4)+math.comb(9, 2)*12+math.comb(13, 2)+8*32+(640-32)//4 == 1248 and
          multiply([1, -6, 5], [1, 8, 48, 248, 1248], 5) == [1, 2, 5, 0, 0], "155 = 1248")
    check(967, (Q(1, 2)+1, 2-Q(1, 2), (1+1)//2) == (Q(3, 2), Q(3, 2), 1) and
          all(abs(z)**2 <= 11 for z in (1, -1)), "reflection sends s to 2 − s")
    check(968, sum(math.gcd(k, 7) == 1 for k in range(7)) == 6 and math.gcd(5, 7) == 1,
          "inertia action of order six")
    phi = [math.comb(6, i)+math.comb(3, i)+int(i == 0) for i in range(7)]
    check(969, phi[0] == 3 and [k % 3 for k in phi] == [0]*6+[1] and
          sum(math.gcd(k, 9) == 1 for k in range(9)) == 6, "reduction is Y⁶")
    check(970, [i for i in range(11) if (i**3-i-1) % 11 == 0] == [6] and
          [v**2 for v in (1, -1, Q(1, 11), Q(-1, 11))] == [1, 1, Q(1, 121), Q(1, 121)],
          "1,1,1/121,1/121")


def central_order_examples(check):
    # Constant, linear and quadratic terms in the coordinate s - 1.
    a = [3, 7, -4]
    check(971, [v-(-1)**i*v for i, v in enumerate(a)] == [0, 14, 0] and
          [v+(-1)**i*v for i, v in enumerate(a)] == [6, 0, -8], "completed derivative is zero")
    c, r = Q(22, 100), Q(81, 100)
    check(972, 1+c+c*c/2 > 1/r and Q(77, 123) > Q(626, 1000) and
          Q(1, 3)-Q(1, 4) == Q(1, 12), "lower bound loses 1/12")
    tail = lambda n: 2*r**n/(c*n*(1-r**4))
    a = [math.ceil(1000*b*r**n/(c*n*n)) for n, b in ((9, 3), (13, 6), (17, 2))]
    check(973, sum(a)+math.ceil(1000*tail(21)) == 48 and tail(5) > 1 and tail(9) < Q(267, 1000)
          and 2*(626-48) > 1150, "half the derivative exceeds 0.578")
    x, y = Q(-4), Q(6)
    check(974, (-25/x, 25*y/x**2) == (Q(25, 4), Q(75, 8)) and
          Q(-100, 27)**2 == Q(-5, 9)**3-25*Q(-5, 9), "y = −100/27")
    # Sign, parity of the factor 2, parity of the factor 5 in each square class.
    rows = [(4, 5), (1, 2), (4, 4)]
    pairs = set()
    for i, j, k in product(range(2), repeat=3):
        pairs.add(tuple(i*z[0] ^ j*z[1] ^ k*z[2] for z in zip(*rows)))
    check(975, len(pairs) == 8 and (5, 6) in pairs and (0, 1) in pairs, "Only the empty product")
    filtered = {(a, b) for a, b in product(range(8), repeat=2) if not (a & 2) and a//4 == b//4}
    check(976, len(filtered) == 16 and {(4, 6), (1, 3)} <= filtered, "rank at most two")
    check(977, pairs == {(a, b) for a, b in filtered if a % 2 == b//2 % 2} and
          (1, 3) in pairs, "realized by P + W")
    check(978, 2**(1+2)*4 == 32 and 32//4//4 == 2, "8·4 = 32")
    check(979, Q(2, 17)**2-2*Q(1, 17) == Q(-30, 289) and Q(13, 13**2) == Q(1, 13),
          "−30/289")
    check(980, all(mm([[s, (s-1)*u], [0, 1]], [[t, (t-1)*u], [0, 1]]) ==
                   [[s*t, (s*t-1)*u], [0, 1]] for s, t, u in product([-1, 1, 3], repeat=3)),
          "Set u = −v")


def reading_examples(check):
    check(981, det([[1, 1], [-2, 3]]) == 5 and (1+2**2)*(1+3**2) == 50 and
          [k for k in range(1, 4) if (3+2) % 5**k == 0] == [1], "−log √50")
    def residue(m, a):
        h = 2**(a-1)
        return [(x+h) % (2*h)-h for x in (1, m, m, m*m)]
    r, s = residue(5, 5), residue(3, 3)
    check(982, r == [1, 5, 5, -7] and dot(r, r) == 100 and r[3]-r[1]*r[2] == -32 and
          dot(s, s) == 20, "determinant is −32")
    check(983, all(math.gcd(*(math.prod(x) - math.prod(64 if z == 0 else z for z in x)
                                for x in product((1, 8, 0), repeat=k))) == 64 for k in range(1, 7)),
          "difference of exactly −64")
    check(984, [round(abs(1+(1j)**j)**2) for j in [1, 2, 4]] == [2, 0, 4] and
          abs(sum(cmath.exp(2j*math.pi*k/3) for k in range(3))) < 1e-10, "factors are 2,0,4")
    check(985, math.prod(Q(5, 2)-i for i in range(4)) == Q(-15, 16) and
          math.prod(Q(3, 2)-i for i in range(3)) == Q(-3, 8), "−15/16")
    b2, b4, b6, b8 = -4, -20, -79, -21
    delta = -b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    check(986, delta == -11**5 and Q((b2*b2-24*b4)**3, delta) == Q(-122023936, 161051)
          and 48**3//64 == 1728, "−122023936/161051")
    def trace(p):
        return p-sum((y*y+y-x**3+x*x+10*x+20) % p == 0 for x, y in product(range(p), repeat=2))
    check(987, (trace(5), trace(2)) == (1, -2) and 2*((Q(1, 5)-2)**2-1) == Q(112, 25),
          "112/25")
    check(988, math.factorial(11) == 39916800 and (29+10)-11 == 28, "39,916,800")
    labels = range(2)
    check(989, all(any(x == y for y in labels) for x in labels) and
          not any(all(x == y for x in labels) for y in labels), "empty intersection")
    check(990, [Q(trace(p)**2, p)-1 for p in (3, 7)] == [Q(-2, 3), Q(-3, 7)] and
          [sum((i**3-i-1) % p == 0 for i in range(p)) for p in (3, 7)] == [0, 1], "−3/7")


def quartic_examples(check):
    check(991, multiply([1, 0, 3], [1, 0, -3, 0, 9]) == [1, 0, 0, 0, 0, 0, 27] and
          (26-32, 25) == (-6, 5**2), "count over 27 is 28")
    g = (1, 0, 3, 4, 2)
    dim = len({min(i, g[i], g[g[i]]) for i in range(5)})
    check(992, dim == 2 and 2*(len(g)-1) == 8, "leaves degree eight")
    check(993, multiply([1, 2, 101], [1, 2, 101]) == [1, 4, 206, 404, 10201] and
          multiply([1, 10, 29], [1, -10, 71, -290, 841]) == [1, 0, 0, 130, 0, 0, 29**3], "10201T⁴")
    check(994, multiply([1, 0, 3, 0, 0], [1, 0, -3], 5) == [1, 0, 0, 0, -9] and
          (-2)**2-5-5 == -6, "product −9")
    check(995, sum((y*y-x**3+x) % 23 == 0 for x, y in product(range(23), repeat=2)) == 23 and
          [i for i in range(23) if (i**3-i-1) % 23 == 0] == [3, 10], "1 + 23T²")
    base = [1, -1]
    pair = multiply(base, base)
    triple = multiply(pair, base)
    check(996, order_at(triple, 1)-order_at(pair, 1) == 1, "order is 3 − 2 = 1")
    check(997, Q(-290, 29) == -10 and Q(841, 29**2) == 1 and
          Q(6, 5)*5 == 6, "−10/√29, 71/29, −10/√29")
    check(998, pow(5, 11, 23) == 22 and 5-sum((y*y-x**3+x) % 5 == 0 for x, y in product(range(5), repeat=2)) == -2 and
          (-2) % 3 == 1 and (-4) % 3 == 2, "order three")
    z = complex(-1, 2)/math.sqrt(5)
    check(999, abs(abs(z)-1) < 1e-14 and abs(z*5**(-Q(1, 2))) < 1 and
          Q(1, 2)+Q(1, 2) == 1, "lies on real part zero")
    q = [1, 6, 23, 78, 169]
    check(1000, multiply([1, -6, 13], q) == [1, 0, 0, 18, 0, 0, 2197] and
          q[1]**2-q[2] == 13 and not any((x**3-x-1) % 13 == 0 for x in range(13)),
          "36 − 23 = 13")


class Reader(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.words = []
        self.feed(path.read_text(encoding="utf-8-sig"))
        self.text = "".join(self.words)

    def handle_data(self, data):
        self.words.append(data)


def verify(recovery_unit=None, reciprocity_unit=None):
    curriculum = Curriculum()
    curriculum.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    findings = {}
    errors = []

    def check(n, witness, marker):
        if n in findings:
            raise ValueError(f"Repeated check for {n}")
        name = curriculum.lessons[n-1]
        if not witness:
            errors.append(f"{n}: worked example failed in {name}")
        if marker not in Reader(ROOT / name).text:
            errors.append(f"{n}: page no longer states {marker!r} in {name}")
        findings[n] = marker

    if recovery_unit is not None or reciprocity_unit is not None:
        if recovery_unit is not None:
            recovery_examples(check, curriculum.lessons, recovery_unit)
        else:
            reciprocity_examples(check, curriculum.lessons, reciprocity_unit)
        if errors:
            raise ValueError("\n".join(errors))
        return findings

    foundations(check)
    arithmetic(check)
    precision_and_waves(check)
    actions_and_places(check)
    covers_and_costs(check)
    tensor_methods(check)
    networks_and_varieties(check)
    homology_and_local_data(check)
    proof_tools(check)
    chart_and_limit_examples(check)
    character_examples(check)
    polynomial_and_prime_examples(check)
    signed_trace_examples(check)
    theta_examples(check)
    hecke_transfer_examples(check)
    global_sign_examples(check)
    bundle_examples(check)
    adelic_examples(check)
    source_reading_examples(check)
    twisted_family_examples(check)
    exceptional_examples(check)
    conductor_examples(check)
    local_field_examples(check)
    inertia_examples(check)
    series_examples(check)
    adelic_measure_examples(check)
    zeta_integral_examples(check)
    completion_examples(check)
    reflection_examples(check)
    central_examples(check)
    cubic_chart_examples(check)
    cover_chart_powers(check)
    frobenius_on_gaps(check)
    etale_site_examples(check)
    character_lines(check)
    adic_model_examples(check)
    compact_curve_examples(check)
    cubic_sign_examples(check)
    genus_two_examples(check)
    legendre_examples(check)
    matrix_orbit_examples(check)
    spherical_examples(check)
    section_examples(check)
    edge_examples(check)
    whittaker_examples(check)
    adelization_examples(check)
    level_eleven_examples(check)
    oldvector_examples(check)
    satake_record_examples(check)
    symmetric_lift_examples(check)
    intermediate_lattice_examples(check)
    geometric_satake_examples(check)
    three_step_examples(check)
    secant_examples(check)
    determinant_tensor_examples(check)
    placement_examples(check)
    two_error_examples(check)
    prime_order_examples(check)
    simultaneous_law_examples(check)
    three_leg_examples(check)
    return_inventory_examples(check)
    local_frequency_examples(check)
    cubic_plane_examples(check)
    weight_one_examples(check)
    cubic_tensor_examples(check)
    dictionary_examples(check)
    monodromy_examples(check)
    central_order_examples(check)
    reading_examples(check)
    quartic_examples(check)
    synthesis_examples(check)
    recovery_examples(check, curriculum.lessons)
    check_recovery_exam()
    reciprocity_examples(check, curriculum.lessons)
    check_reciprocity_exam()
    missing = set(range(1, LESSONS + 1)) - findings.keys()
    if missing:
        errors.append(f"No check for {sorted(missing)}")
    if errors:
        raise ValueError("\n".join(errors))
    return findings


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    unit = parser.add_mutually_exclusive_group()
    unit.add_argument("--reciprocity-unit", type=int, choices=RECIPROCITY_UNITS,
                      help="Check the examples, activity mix and reviews for one Volume XIII unit")
    unit.add_argument("--recovery-unit", type=int, choices=UNIT_CHECKS,
                      help="Check the examples, activity mix and reviews for one Volume XII unit")
    args = parser.parse_args()
    print(f"{len(verify(args.recovery_unit, args.reciprocity_unit))} worked examples checked against the lesson text.")
