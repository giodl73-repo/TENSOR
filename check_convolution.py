"""Independent finite checks for TENSOR IX. Run with Python 3.12 or later.

Compute with flags, differentials, small integer matrices and binary contractions.
These checks cover examples and counterexamples, not the general theorems.
"""

import re
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, gcd, prod
from pathlib import Path


def expect(found, wanted, label):
    if found != wanted:
        raise AssertionError(f"{label} obtained {found}, expected {wanted}")


def planes(p):
    """All rank-two reduced echelon bases of subspaces of F_p^4."""
    for i, j in combinations(range(4), 2):
        slots = [(a, b) for a, lead in enumerate((i, j))
                 for b in range(lead+1, 4) if b != j]
        for values in product(range(p), repeat=len(slots)):
            rows = [[0]*4 for _ in range(2)]
            rows[0][i] = rows[1][j] = 1
            for (a, b), x in zip(slots, values, strict=True):
                rows[a][b] = x
            yield i, j, rows


def two_steps(p):
    """Test invariance by t on each candidate plane. Count chains above it."""
    counts = Counter()
    tested = 0
    for i, j, (a, b) in planes(p):
        tested += 1
        for x, y, _, _ in (a, b):
            v = (0, 0, x, y)
            if any((v[k]-v[i]*a[k]-v[j]*b[k]) % p for k in range(4)):
                break
        else:
            # Only the image of t gives a plane with zero quotient operator.
            counts[p+1 if (i, j) == (2, 3) else 1] += 1
    expect(tested, (p*p+1)*(p*p+p+1), "ambient planes")
    expect(counts, {1: p*(p+1), p+1: 1}, "cyclic and scalar fibers")
    expect(sum(k*v for k, v in counts.items()), (p+1)**2, "all two-step chains")
    graph = 0
    for a, b, c, d in product(range(p), repeat=4):
        if not any(v % p for v in (a*a+b*c, b*(a+d), c*(a+d), b*c+d*d)):
            graph += 1
            expect(((a+d) % p, (a*d-b*c) % p), (0, 0), "trace and determinant")
    expect(graph, p*p, "graph chart")
    return tested, counts


def flags(p):
    """A line u and a normal n for its containing plane, both projective."""
    points = [(1, a, b) for a, b in product(range(p), repeat=2)]
    points += [(0, 1, b) for b in range(p)] + [(0, 0, 1)]
    total = mixed = cyclic = 0
    for u, n in product(points, repeat=2):
        if sum(a*b for a, b in zip(u, n, strict=True)) % p:
            continue
        total += 1
        # N(x,y,z) = (y,0,0). Check Nu = 0, N(V) in the plane and
        # N(plane) in u on the three generators given by crossing n with each axis.
        generators = [(0, n[2], -n[1]), (-n[2], 0, n[0]), (n[1], -n[0], 0)]

        def in_line(v):
            return all((u[i]*v[j]-u[j]*v[i]) % p == 0 for i, j in combinations(range(3), 2))

        if u[1] == n[0] == 0 and all(in_line((v[1], 0, 0)) for v in generators):
            mixed += 1
        # Now repeat for the single string N(x,y,z) = (y,z,0).
        if u[1:] == (0, 0) and n[:2] == (0, 0) and all(
                in_line((v[1], v[2], 0)) for v in generators):
            cyclic += 1
    expect((cyclic, mixed, total), (1, 2*p+1, (p*p+p+1)*(p+1)), "flag fibers")
    return cyclic, mixed, total


def paths(n):
    values = Counter()
    for path in product((1, -1), repeat=n):
        height = 0
        for step in path:
            height += step
            if height < 0:
                break
        else:
            values[path.count(-1)] += 1
    expect(dict(values), {j: comb(n, j)-(comb(n, j-1) if j else 0)
                          for j in range(n//2+1)}, "reflected paths")
    expect(sum((n-2*j+1)*v for j, v in values.items()), 2**n, "dimension sum")
    return values


def elimination(rows):
    """Rank over Q and signed determinant for a square matrix."""
    a = [list(map(Q, row)) for row in rows]
    k, d = 0, 1
    for j in range(len(a[0])):
        i = next((h for h in range(k, len(a)) if a[h][j]), None)
        if i is None:
            continue
        if i != k:
            a[k], a[i] = a[i], a[k]
            d = -d
        d *= a[k][j]
        for h in range(k+1, len(a)):
            if a[h][j]:
                s = a[h][j]/a[k][j]
                for l in range(j, len(a[h])):
                    a[h][l] -= s*a[k][l]
        k += 1
    return k, d if k == len(a) == len(a[0]) else 0


ALPHABET = range(3)
WORDS = list(product(ALPHABET, repeat=3))


def sign(i, j, k):
    return (j-i)*(k-i)*(k-j)//2


def tangents():
    axes = [tuple(int(i == j) for j in ALPHABET) for i in ALPHABET]
    row = []
    ranks = []
    for triples in [(a, a, a) for a in axes] + [((1, 1, 1),)*3, tuple(axes)]:
        for slot, v in product(ALPHABET, axes):
            data = list(triples)
            data[slot] = v
            row.append([prod(a[q] for a, q in zip(data, w, strict=True)) for w in WORDS])
        ranks.append(elimination(row)[0])
        if len(ranks) == 4:
            for tangent in row:
                expect(sum(z*sign(*w) for z, w in zip(tangent, WORDS, strict=True)), 0,
                       "missing direction")
    expect(ranks, [7, 14, 21, 26, 27], "affine tangent sums")
    return ranks


def alternating_array():
    terms = [((0, 1, 1), (0,), (1,)), ((-1, 0, -1), (1,), (0,)),
             ((0, -1, 0), (0, 2), (1, 2)), ((-1, 1, 0), (2,), (0, 1, 2)),
             ((1, 0, 0), (1, 2), (0, 2))]
    for i, j, k in WORDS:
        value = sum(a[i] for a, rows, cols in terms if j in rows and k in cols)
        expect(value, sign(i, j, k), "five products")
        extremal = sum(prod(s[q] for q in (1, 2, i, j, k))
                       for s in product([1], [-1, 1], [-1, 1]))
        expect(extremal, 4*abs(value), "permanent")
    pairs = list(product(ALPHABET, repeat=2))
    contracted = [[sum(sign(i, j, k)*sign(h, j, m) for j in ALPHABET)
                   for i, h in pairs] for k, m in pairs]
    expect(elimination(contracted), (9, -2), "two-copy contraction")


def wedge(u, v):
    def entry(i, j, k):
        s = sign(i, j, k)
        return u if s == 1 else v if s == -1 else 0
    pairs = list(product(ALPHABET, repeat=2))
    rows = [[sum(entry(i, j, k)*sign(i, l, m) for i in ALPHABET)
             for j, l in pairs] for k, m in pairs]
    rank, determinant = elimination(rows)
    expect(determinant, (u*v)**3*(u**3-v**3), "wedge determinant")
    expect(rank, (9 if u != v else 8) if u*v else (6 if u or v else 0), "wedge rank")
    return rank, determinant


def progression(r, q):
    """Construct all three matrices, including a check of the denominator grid."""
    t, b = 2**q, q*(r-1)
    z = [[Q(t)**(j-i) for j in range(r)] for i in range(r)]
    g = [[-x if j > i else 0 for j, x in enumerate(row)] for i, row in enumerate(z)]
    e = [[-x if j < i else 0 for j, x in enumerate(row)] for i, row in enumerate(z)]
    norm2 = 0
    for i, j in product(range(r), repeat=2):
        expect(z[i][j]+g[i][j]+e[i][j], int(i == j), "two-error identity")
        expect((g[i][j] % t, z[i][j]*2**b % 1), (0, 0), "allowed grids")
        norm2 += e[i][j]**2
    expect(z[-1][0].denominator, 2**b, "least b")
    expect(elimination(z)[0], 1, "approximation rank")
    expect(norm2, sum((r-j)*Q(t)**(-2*j) for j in range(1, r)), "error norm")
    expect(norm2*(t*t-1) < r, True, "uniform relative error")
    return norm2


def prime_power(d, p):
    t = 1
    while d % p == 0:
        t *= p
        d //= p
    return t


def prime_bound(rows, primes):
    """Two rows, arbitrary width. Compare exponentials exactly, also at equality."""
    a, b = rows
    d = gcd(*a, *b)
    v = gcd(*(a[i]*b[j]-b[i]*a[j] for i, j in combinations(range(len(a)), 2)))
    factors = (d, v//d) if v else (d,)
    r, divisor = len(factors), prod(factors)
    entries = [(i, j, abs(x)) for i, row in enumerate(rows) for j, x in enumerate(row) if x]
    scaled = len(entries) == r and all(len({x[i] for x in entries}) == r for i in (0, 1))
    scaled = scaled and all(x == d for _, _, x in entries)
    norm2 = sum(x*x for _, _, x in entries)
    top = Q(norm2, r)**r
    expect(divisor**2 <= top, True, "minor volume")
    weights = [[Q(1, prime_power(c, p)) for c in factors] for p in primes if divisor % p == 0]
    expect(prod(prod(w) for w in weights)*divisor, 1, "tested primes")
    for scale in (1, 2, 3):
        inverse = prod(r/sum(x**scale for x in w) for w in weights)
        expect(inverse**r <= divisor**scale, True, "prime means")
        expect(inverse**(2*r) == top**scale, scaled, "equality classification")
    return r, scaled


def binary_rank(words, selected):
    """Build the endpoint array by pairing words, then eliminate packed columns."""
    basis = {}
    for a in words:
        mask = 0
        for j, c in enumerate(words):
            if all(x != y for x, y in zip(a, c, strict=True)):
                b = "".join(str(6-int(x)-int(y)) for x, y in zip(a, c, strict=True))
                if b in selected:
                    mask |= 1 << j
        while mask:
            k = mask.bit_length()
            if k not in basis:
                basis[k] = mask
                break
            mask ^= basis[k]
    return len(basis)


def contractions():
    html = Path(__file__).with_name("eight-units-and-a-two.html").read_text(encoding="utf-8")
    match = re.search(r'const all="([123 ]+)"\.split', html)
    if not match:
        raise ValueError("Missing middle words for lesson 894")
    terms = match[1].split()
    expect((len(terms), len(set(terms))), (24, 24), "middle word list")
    words = ["".join(x) for x in product("123", repeat=4)]
    expect(set(terms) <= set(words), True, "middle alphabet")
    paired = {x for x in words if x[0] == x[1] and x[2] == x[3]}
    values = [[binary_rank(words, chosen ^ set(terms[:j])) for j in range(len(terms)+1)]
              for chosen in (set(), paired)]
    expect((values[0][0], values[1][0], values[0][-1], values[1][-1]), (0, 64, 80, 78),
           "four-copy contractions")
    expect(all(k % 2 == 0 and k <= 80 for row in values for k in row), True, "parity")
    for n, expected in [(1, 2), (2, 8)]:
        w = ["".join(x) for x in product("123", repeat=n)]
        ranks = [binary_rank(w, {x for x, hit in zip(w, flags, strict=True) if hit})
                 for flags in product((False, True), repeat=len(w))]
        expect(max(ranks), expected, "all binary contractions")
    return values


def main():
    fields = (2, 3, 5, 7, 11, 13)
    plane_count = sum(two_steps(p)[0] for p in fields)
    flag_count = sum(flags(p)[2] for p in fields)
    for n in range(1, 13):
        paths(n)
    print(f"{plane_count} planes, {flag_count} full flags over {len(fields)} prime fields.")
    print("Tangent dimensions", tangents())
    alternating_array()
    for u, v in product(range(-5, 6), repeat=2):
        wedge(u, v)
    print("Five-term and signed four-term expansions, 121 wedge maps and the paired contraction.")
    for r, q in product(range(2, 11), range(1, 7)):
        progression(r, q)
    counts = Counter()
    for x in product(range(-2, 3), repeat=6):
        if any(x):
            counts[prime_bound([x[:3], x[3:]], (2, 3, 5, 7))] += 1
    print(f"54 dyadic approximations, {counts.total()} nonzero integer matrices at three scales, "
          f"{sum(v for (r, yes), v in counts.items() if yes)} equality cases per scale.")
    results = contractions()
    print("All 520 binary one- and two-copy contractions, 50 four-copy tests.")
    print(f"Four copies: separate pairs {results[1][0]}, joint {results[0][-1]}, "
          f"sum of the two tests {results[1][-1]}.")


if __name__ == "__main__":
    main()
