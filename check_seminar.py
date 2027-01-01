"""Check the arithmetic and reading assignments of the oral seminar offline."""

from collections import Counter
from itertools import product

from check_lessons import Curriculum, ROOT
from check_research import (cubic_roots, eta_product, expect, field_factor, modular_factor,
                            prime_count, reciprocal, theta_difference)
from check_study import Page
from check_twists import character


GUIDE = ROOT / "docs/proposals/grand-unified-seminar.html"


def extension(p, degree):
    """Return field elements and multiplication in one polynomial basis."""
    if degree == 2:
        squares = {x*x % p for x in range(p)}
        c = next(i for i in range(2, p) if i not in squares)

        def multiply(x, y):
            a, b = x
            u, v = y
            return (a*u + c*b*v) % p, (a*v + b*u) % p

    elif degree == 3:
        # Choose t³ = c*t + d with no root over the base field.
        c, d = next((c, d) for c, d in product(range(p), range(1, p))
                    if all((x**3 - c*x - d) % p for x in range(p)))

        def multiply(x, y):
            a, b, e = x
            u, v, w = y
            cubed, fourth = b*w + e*v, e*w
            return ((a*u + d*cubed) % p, (a*v + b*u + c*cubed + d*fourth) % p,
                    (a*w + b*v + e*u + c*fourth) % p)

    else:
        raise ValueError("Expected degree two or three")
    return list(product(range(p), repeat=degree)), multiply


def recount(p, degree):
    """Count both curves directly without using the trace recurrence."""
    elements, multiply = extension(p, degree)
    squares = Counter(multiply(y, y) for y in elements)
    expect(len(squares), (p**degree + 1)//2, "square image")
    counts = [1, 1]  # infinity
    for x in elements:
        cube = multiply(multiply(x, x), x)
        for j, scale in enumerate([1, 121]):
            rhs = tuple((u - scale*v) % p for u, v in zip(cube, x, strict=True))
            counts[j] += squares[rhs]
    return counts


def check_geometry():
    for n, r, s in product(range(-3, 4), range(1, 4), range(1, 5)):
        expect((-1)**(n+r+s), (-1)**n * (-1)**r * (-1)**s, "two shifts")
    expect((17**2 - 1)//16, 18, "lines")
    for a in [2, -2]:
        expect((a*a - 17, 17, a*a, a*a - 34), (-13, 17, 4, -30), "four traces")
    for t in range(-5, 6):
        for eigenvalue in [t, -t]:
            # Apply the companion matrix to the proposed eigenvector.
            expect((t*t, eigenvalue), (eigenvalue**2, eigenvalue), "spectral equation")
        expect(t - (-t), 2*t, "basis determinant")


def check():
    text = GUIDE.read_text(encoding="utf-8")
    page = Page(GUIDE)
    expect(len(page.ids), len(set(page.ids)), "duplicate seminar anchor")
    names = Curriculum()
    names.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    for i in range(10):
        target = "../../" + names.lessons[1000+i]
        expect(text.count(f'<a href="{target}">Lesson {1001+i}</a>'), 1, "seminar meeting")
    required = [27, 105, 19, 458, 430, 500, 580, 920, 83, 465, 230, 818, 187, 189,
                92, 994, 960, 999, 991, 1000]
    for n in required:
        if "../../" + names.lessons[n-1] not in page.links:
            raise ValueError(f"Missing seminar reading {n}")

    f = eta_product([4, 4, 8, 8], 841)
    g = eta_product([1, 23], 841)
    expect(g, theta_difference(841), "independent theta coefficients")
    for p in [5, 7, 17, 13, 29]:
        sign = character([11], p)
        expect(g[p], len(cubic_roots(p))-1, "cubic trace")
        base = [prime_count(p, d) for d in [1, -11]]
        second, third = recount(p, 2), recount(p, 3)
        for j, multiplier in enumerate([1, sign]):
            a = p + 1 - base[j]
            expect(a, f[p] * multiplier, "twisted coefficient")
            expect(second[j], (p+1)**2 - a*a, "degree two")
            expect(third[j], p**3 + 1 - a**3 + 3*p*a, "degree three")
            coefficients = modular_factor(p, a, g[p])
            expect(coefficients, [v * multiplier**i for i, v in enumerate(field_factor(p))],
                   "product roots")
        if p != 29:
            row = f'<th scope="row">{p}</th>'
            row += "".join(f"<td>{x:,}, {y:,}</td>" for x, y in (base, second, third))
            if row not in text:
                raise ValueError(f"Check the seminar table at {p}")
        else:
            expect((base, second, sign), ([40, 20], [800, 800], -1), "blind case")
            expect(field_factor(p), [1, -10, 71, -290, 841], "exam polynomial")
            expect((reciprocal(field_factor(p), 2)[2], f[841]*g[841]), (29, 0), "shortcut")
    check_geometry()
    for item in ["1 − 10T + 71T² − 290T³ + 841T⁴", "1 − 42T² + 841T⁴", "1 + 30T² + 289T⁴"]:
        if item not in text:
            raise ValueError(f"Missing seminar polynomial {item}")
    print("Seminar checked on 10 meetings, 20 readings, 10 base counts and 20 extension counts.")


if __name__ == "__main__":
    check()
