"""Compare direct counts, an eta product and Tunnell's formula on the Volume VI twists.

This optional numerical cross-check uses no external files. The local comparisons are
exact. The comparison of the two central values uses floating-point arithmetic.
"""

from collections import Counter
from math import exp, fsum, isqrt, pi, prod, sqrt


CUTOFF = 7200


def eta_product():
    """Expand q times the product of (1-q^(4r))²(1-q^(8r))²."""
    coeff = [0] * (CUTOFF + 1)
    coeff[1] = 1
    for step in (4, 4, 8, 8):
        for r in range(step, CUTOFF + 1, step):
            for j in range(CUTOFF, r, -1):
                coeff[j] -= coeff[j-r]
    return coeff


def character(factors, n):
    """Evaluate the product of Legendre symbols, including vanishing at nonunits."""
    return prod({0: 0, 1: 1, p-1: -1}[pow(n, p//2, p)] for p in factors)


def direct_trace(m, p):
    heights = Counter(y*y % p for y in range(p))
    return p - sum(heights[(x**3 - m*m*x) % p] for x in range(p))


def triples(m, h):
    """Count signed triples directly, without the slice formula used in the book."""
    bound = isqrt(m)
    grid = range(-bound, bound+1)
    return sum(2*x*x + y*y + h*z*z == m for x in grid for y in grid for z in grid)


def main():
    primes = [p for p in range(3, 150, 2) if all(p % a for a in range(2, isqrt(p)+1))]
    twists = [m for m in range(1, 150, 2) if all(m % (a*a) for a in range(3, isqrt(m)+1, 2))]
    coeff = eta_product()
    counts = Counter()
    residuals = []
    for m in twists:
        factors = [p for p in primes if m % p == 0]
        if prod(factors) != m:
            raise ValueError(f"Incomplete factorization of {m}")
        for p in primes:
            if p > 127:
                break
            trace = direct_trace(m, p)
            if trace != coeff[p] * character(factors, p):
                raise ValueError(f"Trace at m={m}, p={p}")
            counts["good" if m % p else "singular"] += 1
            if p*p <= CUTOFF:
                expected = trace**2 - p if m % p else 0
                if coeff[p*p] * character(factors, p*p) != expected:
                    raise ValueError(f"Prime square at m={m}, p={p}")
                counts["squares"] += 1

        sign = character(factors, -2)
        if sign != (1 if m % 8 in (1, 3) else -1):
            raise ValueError(f"Root number at {m}")
        scale = pi / (2*sqrt(2)*m)
        # The untwisted form is supported at n = 1 mod 4. See lessons 591–592
        # for the central series and the tail bound 4r^(K+1)/(1-r).
        center = (1+sign) * fsum(coeff[n] * character(factors, n) * exp(-scale*n)/n
                                for n in range(1, CUTOFF+1, 4))
        if m == 1:
            base_value = center
        twice_d = 2*triples(m, 32) - triples(m, 8)
        if sign == -1 and twice_d:
            raise ValueError(f"Forced zero missing at {m}")
        if sign == 1 and twice_d == 0:
            counts["even zero"] += 1
        gap = abs(center - base_value * twice_d**2 / (4*sqrt(m)))
        if not gap < 1e-11:
            raise ValueError(f"Central comparison at {m} differs by {gap}")
        residuals.append(gap)

    print(f"{len(twists)} twists, {counts['good']} good and {counts['singular']} singular counts, "
          f"{counts['squares']} prime squares.")
    print(f"{counts['even zero']} positive signs with zero ternary coefficient. "
          f"Maximum absolute numerical difference {max(residuals):.3g}.")


if __name__ == "__main__":
    main()
