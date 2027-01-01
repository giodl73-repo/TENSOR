"""Recompute finite examples in TENSOR X with Python 3.12 or later.

The field route counts solutions. The modular route expands two eta products.
The finite comparisons do not prove the transfer theorem or verify Lean proofs.
"""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import ceil, gcd, isqrt, prod


def expect(found, wanted, label):
    if found != wanted:
        raise AssertionError(f"{label} obtained {found}, expected {wanted}")


def primes(bound):
    return [p for p in range(2, bound+1) if all(p % d for d in range(2, isqrt(p)+1))]


def cubic_roots(p):
    return [x for x in range(p) if (x**3-x-1) % p == 0]


def field_degrees(p):
    # X³ − X − 1 has discriminant −23. The double root at 23 gives just one place.
    if p == 23:
        return (1, 1)
    return {0: (3,), 1: (1, 2), 3: (1, 1, 1)}[len(cubic_roots(p))]


def prime_count(p, d=1):
    """Count y² = x³ − d²x including infinity."""
    squares = Counter(y*y % p for y in range(p))
    return 1 + sum(squares[(x**3-d*d*x) % p] for x in range(p))


@cache
def extension_count(p, f):
    """Direct count for C over a residue field. No base trace as input."""
    if f == 1:
        return prime_count(p)
    if f == 2:
        # u² is a nonsquare.
        squares = {x*x % p for x in range(p)}
        reduction = (next(r for r in range(2, p) if r not in squares), 0)
    elif f == 3 and not cubic_roots(p):
        # u³ = u + 1, irreducible by the root test.
        reduction = (1, 1, 0)
    else:
        raise ValueError(f"Need an irreducible polynomial for ({p}, {f})")

    def times(a, b):
        c = [0]*(2*f-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        for t in range(f-2, -1, -1):
            for i, m in enumerate(reduction):
                c[t+i] += m*c[t+f]
        return tuple(x % p for x in c[:f])

    squares = Counter(times(y, y) for y in product(range(p), repeat=f))
    expect(len(squares), (p**f+1)//2, f"squares over {p}^{f}")
    count = 1
    for x in product(range(p), repeat=f):
        cube = times(times(x, x), x)
        count += squares[tuple((a-b) % p for a, b in zip(cube, x, strict=True))]
    return count


def multiply(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def quotient(top, bottom):
    """Divide in ascending powers, then check the entire remainder."""
    expect(bottom[0], 1, "constant term")
    rem = top.copy()
    result = []
    for i in range(len(top)-len(bottom)+1):
        q = rem[i]
        result.append(q)
        for j, b in enumerate(bottom):
            rem[i+j] -= q*b
    expect(rem, [0]*len(top), "polynomial division")
    return result


def reciprocal(poly, limit):
    a = [1]
    for n in range(1, limit+1):
        a.append(-sum(poly[j]*a[n-j] for j in range(1, min(n+1, len(poly)))))
    return a


def field_factor(p, direct=True):
    if p == 2:
        return [1]  # The cubic is unramified here. The curve has no inertia invariants.
    t = [2, p + 1 - prime_count(p)]
    upstairs = [1]
    for f in field_degrees(p):
        if direct:
            trace = p**f + 1 - extension_count(p, f)
        else:
            while len(t) <= f:
                t.append(t[1]*t[-1] - p*t[-2])
            trace = t[f]
        gap = [0]*(f-1)
        upstairs = multiply(upstairs, [1, *gap, -trace, *gap, p**f])
    return quotient(upstairs, [1, -t[1], p])


def eta_product(scales, limit):
    """Multiply via the pentagonal-number expansion. Coefficient 0 is included."""
    expect(sum(scales), 24, "initial exponent one")
    a = [0, 1]+[0]*(limit-1)
    for d in scales:
        b = [0]*(limit+1)
        for k in range(-isqrt(limit), isqrt(limit)+1):
            shift = d*k*(3*k-1)//2
            sign = 1 if k % 2 == 0 else -1
            for j in range(1, limit+1-shift):
                b[j+shift] += sign*a[j]
        a = b
    return a


def theta_difference(limit):
    # Each form is at least (x² + y²)/2.
    radius = isqrt(2*limit)
    counts = [0]*(limit+1)
    for x, y in product(range(-radius, radius+1), repeat=2):
        m = x*x + x*y + 6*y*y
        n = 2*x*x + x*y + 3*y*y
        if m <= limit:
            counts[m] += 1
        if n <= limit:
            counts[n] -= 1
    expect(all(c % 2 == 0 for c in counts), True, "theta parity")
    return [c//2 for c in counts]


def sign(p):
    return {0: 0, 1: 1, 22: -1}[pow(p, 11, 23)]


def modular_factor(p, a, b):
    if p == 2:
        return [1]
    if p == 23:
        return [1, -a*b, p*b*b]
    e = sign(p)
    return [1, -a*b, e*(a*a-2*p)+p*b*b, -p*e*a*b, p*p]


def compare_routes(limit=2048):
    curve = eta_product([4, 4, 8, 8], limit)
    artin = eta_product([1, 23], limit)
    expect(artin, theta_difference(limit), "theta and eta coefficients")
    expect(cubic_roots(23), [3, 10], "ramified roots")
    expect((3*10**2-1) % 23, 0, "double root")
    expect([extension_count(5, f) for f in (1, 2)], [8, 32], "opening fields")
    expect(field_factor(5), [1, 0, 6, 0, 25], "quartic at 5")
    expect(extension_count(13, 3), 2216, "closing field")
    expect(field_factor(13), [1, 6, 23, 78, 169], "quartic at 13")
    checks = 0
    small = 0
    kinds = Counter()
    for p in primes(limit):
        a, b, e = curve[p], artin[p], sign(p)
        kinds[field_degrees(p)] += 1
        expect(b, len(cubic_roots(p))-1, f"cubic trace {p}")
        expect(e, {(3,): 1, (1, 2): -1, (1, 1, 1): 1, (1, 1): 0}[field_degrees(p)],
               f"cubic sign {p}")
        if p != 2:
            expect(a, p+1-prime_count(p), f"curve trace {p}")
        poly = modular_factor(p, a, b)
        expect(poly, field_factor(p, direct=False), f"two routes {p}")
        if p <= 43:
            expect(poly, field_factor(p), f"direct field route {p}")
            small += 1
        # Test all powers up to exponent eight. The missing cross term starts at p².
        left = reciprocal([1] if p == 2 else [1, -a, p], 8)
        right = reciprocal([1, -b, e], 8)
        tensor = reciprocal(poly, 8)
        for j in range(1, 9):
            if p**j <= limit:
                expect((left[j], right[j]), (curve[p**j], artin[p**j]), f"eta at {p}^{j}")
            cross = p*e*tensor[j-2] if j >= 2 and p != 2 else 0
            expect(left[j]*right[j], tensor[j]-cross, f"diagonal correction at {p}^{j}")
            checks += 1
    print(f"Matched {limit} positive theta and eta coefficients. Local factors at {sum(kinds.values())} "
          f"primes, {small} through 43 including direct extension counts, {checks} prime powers.")
    print("Residue degrees and counts", dict(kinds))


def returns():
    """Recover closed-orbit counts both by subtraction and from the local series."""
    for p in (3, 5, 7, 11, 13):
        trace = p+1-prime_count(p)
        power = [2, trace]
        orbits = [0]
        series = [1]+[0]*16
        for m in range(1, len(series)):
            if m > 1:
                power.append(trace*power[-1]-p*power[-2])
            raw = p**m + 1 - power[m]
            new = raw-sum(d*orbits[d] for d in range(1, m) if m % d == 0)
            expect(new % m == 0 and new >= 0, True, "orbit cardinality")
            orbits.append(new//m)
            # Multiply by (1-T^m)^(-orbits[m]) one coefficient at a time.
            term = [1]
            for k in range(1, (len(series)-1)//m+1):
                term += [0]*(m-1) + [term[-1]*(orbits[m]+k-1)//k]
            series = multiply(series, term)[:len(series)]
        expect(multiply(series, [1, -1-p, p])[:17], [1, -trace, p]+[0]*14, "orbit product")
        if p == 5:
            expect([orbits[j] for j in [1, 2, 3, 6]], [8, 12, 32, 2544], "5, first returns")
        if p == 3:
            expect(orbits[6], 124, "3, first returns")
    print("Orbit products through degree 16 at five primes.")


def add(left, right):
    """Chord law on E_5 with rational coordinates and None at infinity."""
    if left is None or right is None:
        return left or right
    x, y = left
    u, v = right
    if x == u and y == -v:
        return None
    slope = (3*x*x-25)/(2*y) if left == right else (v-y)/(u-x)
    z = slope*slope-x-u
    w = slope*(x-z)-y
    expect(w*w, z**3-25*z, "chord")
    return z, w


def square_class(x):
    """Signed square-free representative for the small rational examples."""
    t = x.numerator*x.denominator
    result = -1 if t < 0 else 1
    t = abs(t)
    if not t:
        raise ValueError("Zero has no square class")
    j = 2
    while j*j <= t:
        while t % j == 0:
            t //= j
            result = result//j if result % j == 0 else result*j
        j += 1
    return result*t


def descent():
    u, v, point = (Q(0), Q(0)), (Q(5), Q(0)), (Q(-4), Q(6))

    def pair(r):
        if r is None:
            return 1, 1
        x, y = r
        expect(y*y, x**3-25*x, "point on E_5")
        # At a root replace that difference by the derivative.
        return square_class(x if x else -25), square_class(x-5 if x != 5 else 50)

    expect(add(point, u), (Q(25, 4), Q(75, 8)), "P + U")
    expect(add(point, v), (Q(-5, 9), Q(-100, 27)), "P + V")
    torsion = [None, u, v, add(u, v)]
    points = torsion + [add(point, w) for w in torsion]
    actual = {pair(r) for r in points}
    expect(len(actual), 8, "rational pairs")
    candidates = {(s*a, s*b) for s in (1, -1) for a in (1, 5) for b in (1, 2, 5, 10)}
    admitted = set()
    for a, b in candidates:
        # Toggle by V to make the first class a 5-adic unit.
        y = square_class(2*b) if a % 5 == 0 else b
        if y % 5 == 0:
            y //= 5
        if y % 5 in {1, 4}:
            admitted.add((a, b))
    expect(actual, admitted, "after the test at 5")
    for p, q in product(points, repeat=2):
        expect(pair(add(p, q)), tuple(square_class(a*b) for a, b in zip(pair(p), pair(q))),
               "Kummer addition")
    print("Descent on E_5, eight rational pairs out of sixteen candidates and 64 addition tests.")


def derivative_bounds():
    """Check the rational inequalities after the analytic estimates in 971–973."""
    lower, upper, r = Q(22, 100), Q(23, 100), Q(81, 100)
    expect(28**2 < 800 < Q(284, 10)**2, True, "root bounds")
    expect(lower < 2*Q(314, 100)/Q(284, 10) < 2*Q(22, 7)/28 < upper, True, "c bounds")
    expect(1 + lower + lower**2/2 > 1/r, True, "exponential")
    first = (1-upper)/(1+upper)
    expect(first > Q(626, 1000), True, "first term")
    a = {p: p+1-prime_count(p, 5) for p in [3, 7, 11, 13, 17, 19]}
    expect([a[j] for j in (3, 7, 11, 19)], [0]*4, "early vanishing")
    terms = {9: a[3]**2-3, 13: a[13], 17: a[17]}
    expect(list(terms.values()), [-3, -6, -2], "early coefficients")
    costs = [abs(b)*r**n/(lower*n*n) for n, b in terms.items()]
    tail = 2*r**21/(lower*21*(1-r**4))
    expect([ceil(1000*u) for u in costs+[tail]], [26, 11, 1, 10], "round costs up")
    bound = first-sum(costs)-tail
    expect(2*bound > Q(115, 100), True, "simple zero")
    print(f"Rational estimates imply a derivative greater than {int(2*bound*1000)}/1000.")
    return costs, tail


def residue(m, a):
    """Paper I example. Return the centered matrix, squared norm, determinant and shortness."""
    h = 2**(a-1)
    entries = [(x+h) % (2*h)-h for x in (1, m, m, m*m)]
    norm = sum(t*t for t in entries)
    det = entries[0]*entries[3]-entries[1]*entries[2]
    return entries, norm, det, 0 < norm < h*h


def comparisons():
    expect([residue(8, a)[-1] for a in range(4, 9)], [False, True, True, False, True],
           "ties and strict bounds")
    expect(residue(5, 5), ([1, 5, 5, -7], 100, -32, True), "short residue")
    # All products grouped by the number of factors equal to 8 and 64.
    for n in range(1, 33):
        differences = [8**i*64**j for j in range(1, n+1) for i in range(n-j+1)]
        expect(gcd(*differences), 64, "modulus retained in a power")
    expect(prod(Q(3, 2)-j for j in range(3)), Q(-3, 8), "fractional mass")
    # Six unitary roots at five for the separate non-CM example.
    b = 5-sum((y*y+y-x**3+x*x+10*x+20) % 5 == 0 for x, y in product(range(5), repeat=2))
    expect(b, 1, "B at 5")
    t = Q(b*b, 5)-1
    sym = [1, -t, t, -1]
    six = multiply(sym, [(-1)**j*z for j, z in enumerate(sym)])
    expect(six, [1, 0, Q(-56, 25), 0, Q(56, 25), 0, -1], "paired signs")
    print("Short residues, the fixed modulus in 32 powers, fractional mass and the degree-six example.")


if __name__ == "__main__":
    returns()
    compare_routes()
    descent()
    derivative_bounds()
    comparisons()
