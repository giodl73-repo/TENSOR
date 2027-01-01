"""Independent enumerations for TENSOR VIII. Run with Python 3.12 or later.

Use actual composite lattices, residue subspaces and integer product coefficients.
These finite tests do not certify the cited local or global theorems.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import isqrt, prod


def expect(found, wanted, label):
    if found != wanted:
        raise AssertionError(f"{label} obtained {found}, expected {wanted}")


@cache
def lattices(p, r, cyclic):
    """Columns (a,0),(b,c) in Hermite form, of index p**r."""
    return tuple((p**j, b, p**(r-j)) for j in range(r+1) for b in range(p**j)
                 if not cyclic or j == 0 or j == r or b % p)


def composite(first, second):
    a, b, c = first
    x, y, z = second
    return a*x, (a*y+b*z) % (a*x), c*z


def shells(p, j, k):
    """Count intermediate lattices separately for every endpoint."""
    counts = Counter(composite(x, y) for x in lattices(p, j, True) for y in lattices(p, k, True))
    expected = {}
    for i in range(min(j, k)+1):
        if i == 0:
            ways = 1
        elif i < min(j, k):
            ways = (p-1)*p**(i-1)
        else:
            ways = (p+1)*p**(i-1) if j == k else p**i
        for h in lattices(p, j+k-2*i, True):
            expected[tuple(x*p**i for x in h)] = ways
    if dict(counts) != expected:
        raise AssertionError(f"Shell composition at {p}, radii {j},{k}")
    return counts.total()


def valuation(x, p, cap):
    """Truncated valuation, including zero."""
    k = 0
    while k < cap and x % p == 0:
        k += 1
        x //= p
    return k


def check_average(p, r):
    # In a uniformly random compact matrix the bottom row is primitive.
    # At diag(p**r,1) its second coordinate sets the triangular valuations.
    m = p**r
    rows = Counter(valuation(y, p, r) for x, y in product(range(m), repeat=2) if x % p or y % p)
    expect(rows.total(), m*m-(m//p)**2, "primitive rows")
    basis = lattices(p, r, True)
    expect(len(basis), (p+1)*p**(r-1), "shell size")
    for t, s in ((1, 1), (-1, 1), (1, -2), (2, 3)):
        # t, s are full normalized induction weights on the two diagonal types.
        def value(pair):
            a, _, c = pair
            return t**valuation(a, p, r)*s**valuation(c, p, r)
        avg = Fraction(sum(t**(r-j)*s**j*n for j, n in rows.items()), rows.total())
        expect(avg*len(basis), sum(map(value, basis)), "translation versus projection")
        all_value = sum(map(value, lattices(p, r, False)))
        expect(all_value, sum((p*t)**j*s**(r-j) for j in range(r+1)), "all-index action")
    return rows.total()


def eta_product(limit, scales):
    """Coefficients of q times the product of (1-q**(m*d))**2 over m>=1 and d in scales.

    The logarithmic derivative gives n*c[n] = -sum w[j]*c[n-j] after
    removing the initial q. Each divisor d*m of j contributes 2*d*m.
    """
    weights = [0]*limit
    for scale in scales:
        for step in range(scale, limit, scale):
            for j in range(step, limit, step):
                weights[j] += 2*step
    c = [1]
    for n in range(1, limit):
        coeff, rem = divmod(-sum(weights[j]*c[n-j] for j in range(1, n+1)), n)
        expect(rem, 0, f"integral eta coefficient at {n+1}")
        c.append(coeff)
    return [0]+c


def heights(p, level):
    if level == 11:
        return [sum((y*y+y-x**3+x*x+10*x+20) % p == 0 for y in range(p)) for x in range(p)]
    if level == 32:
        return [sum((y*y-x**3+x) % p == 0 for y in range(p)) for x in range(p)]
    raise ValueError("Only the two specified course curves are supported")


def coefficients():
    total = 0
    for level, a in [(11, eta_product(5445, (1, 11))), (32, eta_product(512, (4, 8)))]:
        for p in range(2, 98):
            if level % p == 0 or any(p % d == 0 for d in range(2, isqrt(p)+1)):
                continue
            trace = p-sum(heights(p, level))
            expect(a[p], trace, f"level {level} at {p}")
            total += 1
            for j in range(1, (len(a)-1)//p+1):
                expect(a[p*j], a[p]*a[j]-(p*a[j//p] if j % p == 0 else 0), "good prime")
        if level == 11:
            for j in range(1, (len(a)-1)//11+1):
                expect(a[11*j], a[j], "split prime")
            expect([a[n] for n in (132, 1452, 5445)], [-2, -2, -2], "mixed indices")
        else:
            expect({n % 4 for n, x in enumerate(a) if x}, {1}, "support of CM form")
    return total


def rank_three(p):
    """Count subspace incidences using canonical homogeneous representatives."""
    vectors = [v for v in product(range(p), repeat=3) if next((x for x in v if x), None) == 1]
    expect(len(vectors), p*p+p+1, "line count")
    total = 0
    for normal in vectors:
        hits = sum(sum(a*b for a, b in zip(normal, v, strict=True)) % p == 0 for v in vectors)
        expect(hits, p+1, "lines per plane")
        total += hits
    return total


def elementary(values, r):
    return sum(prod(row) for row in combinations(values, r))


def complete(values, max_degree):
    out = [1]+[0]*max_degree
    for x in values:
        for r in range(1, len(out)):
            out[r] += x*out[r-1]
    return out


def transfers():
    count = 0
    values = (1, -1, 2, 1j, -1j)
    for u, v, a, b in product(values, repeat=4):
        left = complete((u, v), 10)
        right = complete((a, b), 10)
        full = complete((u*a, u*b, v*a, v*b), 10)
        for r in range(11):
            correction = u*v*a*b*full[r-2] if r >= 2 else 0
            expect(left[r]*right[r], full[r]-correction, "coefficientwise product")
            count += 1
        d = u*v
        triple = (u*u, d, v*v)
        expect([elementary(triple, j) for j in range(1, 4)],
               [left[2], d*left[2], d**3], "symmetric triple")
    return count


def main():
    small = (2, 3, 5, 7)
    paths = sum(shells(p, j, k) for p in small for j in range(1, 5) for k in range(1, 6-j))
    rows = sum(check_average(p, r) for p in small for r in range(1, 4))
    print(f"{paths} paths by endpoint and {rows} primitive rows checked.")
    print(f"{coefficients()} good-prime curve counts agree with two eta expansions.")
    print(f"{sum(map(rank_three, small))} line and plane incidences. "
          f"{transfers()} tensor coefficients checked.")


if __name__ == "__main__":
    main()
