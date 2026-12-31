"""Independent small-field checks for Volume VII. Run with Python 3.12 or later.

No course formulas or stored point tables are used for the enumerations.
Only the explicit classroom fields listed below are needed.
"""

from collections import Counter
from itertools import product
from math import comb, isqrt


# Low coefficients first. Append a monic leading term of degree len(relation).
RELATIONS = {
    (3, 2): (1, 0),
    (3, 3): (2, 2, 0),
    (3, 5): (1, 0, 0, 0, 2),
    (3, 4): (2, 0, 0, 1),
    (5, 2): (3, 0),
    (5, 3): (1, 1, 0),
    (5, 4): (3, 0, 0, 0),
    (7, 2): (1, 0),
    (7, 3): (2, 0, 0),
    (7, 4): (1, 0, 0, 1),
    (11, 2): (9, 0),
    (13, 2): (11, 0),
}


def expect(result, expected, label):
    if result != expected:
        raise ValueError(f"{label} gave {result!r}, expected {expected!r}")


def remainder(coefficients, relation, p):
    """Reduce by a monic polynomial, including when testing irreducibility."""
    values = list(coefficients)
    n = len(relation)
    while len(values) > n:
        leading = values.pop()
        for j, c in enumerate(relation):
            values[len(values)-n+j] -= leading*c
    return tuple(v % p for v in values)


class ClassroomField:
    """Elements are tuples in the polynomial basis 1,t,...,t^(r-1)."""

    def __init__(self, p, r):
        if p < 3 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
            raise ValueError("Use an odd prime")
        self.p = p
        self.r = r
        self.q = p**r
        self.relation = RELATIONS[p, r] if r > 1 else (0,)
        for d in range(1, r//2+1):
            for divisor in product(range(p), repeat=d):
                if not any(remainder((*self.relation, 1), divisor, p)):
                    raise ValueError(f"Reducible polynomial in the table at {p}, {r}")
        self.elements = list(product(range(p), repeat=r))
        self.zero = self.constant(0)
        self.one = self.constant(1)
        self.squares = Counter(self.mul(y, y) for y in self.elements)
        expect(Counter(self.squares.values()), Counter({1: 1, 2: (self.q-1)//2}), self.q)

    def constant(self, c):
        return (c % self.p,) + (0,)*(self.r-1)

    def sub(self, x, y):
        return tuple((a-b) % self.p for a, b in zip(x, y, strict=True))

    def mul(self, x, y):
        values = [0]*(2*self.r-1)
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                values[i+j] += a*b
        return remainder(values, self.relation, self.p)

    def value(self, f, x):
        v = self.constant(f[-1])
        for c in reversed(f[:-1]):
            v = self.sub(self.mul(v, x), self.constant(-c))
        return v

    def count(self, f):
        degree = len(f)-1
        infinity = 1 if degree % 2 else self.squares[self.constant(f[-1])]
        return infinity + sum(self.squares[self.value(f, x)] for x in self.elements)


def test_curves():
    # Each entry gives N1,...,N4. Recompute directly by enumerating all x
    # and counting square roots, with the infinity chart handled separately.
    cases = [
        (3, (1, -1, 0, 0, 0, 1), (7, 15, 19, 83)),
        (3, (1, 0, 0, 0, 0, 1), (4, 10, 28, 118)),
        (3, (0, -1, 0, 0, 0, 1), (4, 6, 28, 110)),
        (3, (2, -2, 0, 0, 0, 2), (1, 15, 37, 83)),
        (5, (1, -1, 0, 0, 0, 1), (11, 31, 101, 651)),
        (5, (1, 1, 0, 0, 0, 1), (6, 46, 126, 526)),
        (5, (0, -1, 0, 0, 0, 1), (6, 6, 126, 526)),
        (5, (1, 2, 0, 0, 0, 1), (6, 26, 126, 726)),
        (7, (1, -1, 0, 0, 0, 1), (7, 49, 322, 2569)),
        (7, (1, 2, 0, 0, 0, 1), (10, 46, 394, 2470)),
    ]
    fields = {(p, r): ClassroomField(p, r) for p, r in product((3, 5, 7), range(1, 5))}
    for p, f, counts in cases:
        measured = tuple(fields[p, r].count(f) for r in range(1, 5))
        expect(measured, counts, (p, f))
        print(f"p={p}, f={f}, counts {measured}")
    for c, expected in [(1, 4), (2, 2)]:
        expect(fields[5, 1].count([1, 0, 0, 0, c]), expected, "quartic")
    for p, f, pair in [(5, [0, -1, 0, 1], (8, 32)), (7, [0, -1, 0, 1], (8, 64)),
                       (5, [1, 1, 0, 1], (9, 27)), (11, [1, -1, 0, 1], (10, 140)),
                       (13, [0, -1, 0, 1], (8, 160))]:
        expect(tuple(ClassroomField(p, r).count(f) for r in (1, 2)), pair, (p, f))
    expect(ClassroomField(3, 5).count([1, -1, 0, 0, 0, 1]), 232, "fifth prediction")
    return len(cases)*4 + 13


def test_coefficients():
    """Compare the trace residue with a coefficient, using all smooth short
    cubics over seven small fields and the matrix entries for selected quintics.
    """
    cubics = quintics = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        k = ClassroomField(p, 1)
        m = (p-1)//2
        # Choose i copies of x³, j of ax and the remainder of b in f^m.
        terms = [(i, 2*m-3*i) for i in range(m+1) if 0 <= 2*m-3*i <= m-i]
        for a, b in product(range(p), repeat=2):
            if (4*a**3+27*b**2) % p == 0:
                continue
            coefficient = sum(comb(m, i)*comb(m-i, j)*a**j*b**(m-i-j) for i, j in terms)
            trace = p+1-k.count([b, a, 0, 1])
            expect(trace % p, coefficient % p, ("cubic", p, a, b))
            cubics += 1
    for p in (3, 5, 7, 11, 13):
        k, extension = ClassroomField(p, 1), ClassroomField(p, 2)
        for a, b in product((-1, 0, 1, 2), range(3)):
            if (5**5*b**4+4**4*a**5) % p == 0:
                continue
            f = (b, a, 0, 0, 0, 1)
            coefficients = Counter({0: 1})
            for _ in range((p-1)//2):
                step = Counter()
                for d, value in coefficients.items():
                    for i, entry in enumerate(f):
                        step[d+i] += entry*value
                coefficients = step
            a11, a12 = coefficients[p-1], coefficients[2*p-1]
            a21, a22 = coefficients[p-2], coefficients[2*p-2]
            s1, s2 = p+1-k.count(f), p*p+1-extension.count(f)
            e2, residue = divmod(s1*s1-s2, 2)
            expect(residue, 0, ("parity", p, a, b))
            expect((s1 % p, e2 % p), ((a11+a22) % p, (a11*a22-a12*a21) % p),
                   ("quintic", p, a, b))
            quintics += 1
    return cubics, quintics


def test_families():
    """Count every smooth setting, including new parameters in extensions."""
    cases = [(p, 1) for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)]
    cases += [(p, 2) for p in (3, 5, 7, 11, 13)] + [(3, 3), (5, 3)]
    total = 0
    for p, r in cases:
        k = ClassroomField(p, r)
        q = k.q
        pairs = [(x, k.mul(x, k.sub(x, k.one))) for x in k.elements]
        traces = {}
        for t in k.elements:
            affine = sum(k.squares[k.mul(v, k.sub(x, t))] for x, v in pairs)
            traces[t] = q-affine
        expect(sum(traces.values()), 0, ("completion", q))
        sign = k.squares[k.constant(-1)]-1
        expect((traces.pop(k.zero), traces.pop(k.one)), (sign, 1), ("singular", q))
        a = list(traces.values())
        expect(sum(a), -1-sign, ("first sum", q))
        expect(sum(x*x for x in a), q*(q-2)-3, ("second sum", q))
        expect(sum(x*x-q for x in a), -3, ("symmetric", q))
        if r == 2:
            old = [traces[k.constant(t)] for t in range(2, p)]
            expect(sum(old), -p*(p-2)-3, ("old trace", q))
            if p in (5, 7):
                expect(sum(x*x-q for x in old), {5: 33, 7: 351}[p], ("old symmetric", q))
        total += len(a)
    return len(cases), total


if __name__ == "__main__":
    counts = test_curves()
    cubics, quintics = test_coefficients()
    cases, settings = test_families()
    print(f"Verified {counts} direct curve counts, residues for {cubics} cubics and {quintics} quintics,")
    print(f"and the family moments over {cases} fields with {settings} smooth settings.")
