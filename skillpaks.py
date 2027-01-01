"""Rebuild or check the optional SkillPaks navigator against the reviewed course."""

import argparse
import json
from html.parser import HTMLParser
from itertools import product
from math import gcd, isqrt, prod
from urllib.parse import urlsplit

from check_lessons import Curriculum, LESSONS, ROOT, UNITS
from check_research import (cubic_roots, eta_product, expect, field_factor,
                            modular_factor, prime_count, reciprocal)
from check_seminar import recount
from check_spectra import lattices
from check_synthesis import grid, legendre_count, probe_values, word_counts
from check_study import Page, PATHS

HERE = ROOT / "skillpaks"
CATALOG = HERE / "catalog.js"
MAPS = ("valley", "coast", "grove", "ice", "stars", "meridian", "canyon", "harbor")
# Copper spans two volumes. Only the first four of its six trials are available.
STRIPES = (4, 4, 4, 4, 4, 4, 4, 6)
ASSETS = ("index.html", "die.svg", "style.css", "catalog.js", "campaign.js", "encounters.js",
          "trials.js", "game.js") + tuple(f"maps/{name}.webp" for name in MAPS)
CODES = "TPLAGSCRUVW"
LABELS = ("Tensors", "Proof", "Langlands", "Local to global", "Geometry",
          "Spectra", "Convolution", "Research", "Synthesis", "Recovery", "Reciprocity")
FIRST = {
    "title": "One polynomial from two routes",
    "route": "First Class", "source": "index.html#routes", "lessons": [27, 47, 33],
    "guide": "Count points on y² = x³ − x, including the point at infinity. "
             "Compare the count with a coefficient of a modular form.",
    "prompt": "At 5 and 7 you find eight points each. Do the two primes have the same trace? "
              "Write both polynomials 1 − aT + pT².",
    "answer": "Use a = p + 1 − #E. At 5, a = −2 gives 1 + 2T + 5T². "
              "At 7, a = 0 gives 1 + 7T². Identical counts can hide different traces.",
}
# Preserve the order within every path. Weave tensor and proof together in White.
PLAN = (
    "F T1 P1", "T2 T3 P2", "T4 T5 P3", "T6 T7 P4",
    "L1 L2 L3", "L4 L5 L6", "L7 L8 A1", "A2 A3 A4",
    "A5 A6 A7", "A8 G1 G2", "G3 G4 G5", "G6 G7 G8",
    "S1 S2 S3", "S4 S5 S6", "S7 S8 C1", "C2 C3 C4",
    "C5 C6 C7", "C8 R1 R2", "R3 R4 R5", "R6 R7 R8",
    "U1 U2 U3", "U4 U5 U6", "U7 U8 U9", "U10 U11 U12",
    "V1 V2 V3", "V4 V5 V6", "V7 V8 V9", "V10 V11 V12",
    "W1 W2 W3", "W4 W5 W6", "W7 W8 W9", "W10 W11 W12",
)
# Suggested detours. Each ten-lesson unit has one home level.
DETOURS = (
    (1, 2, 3, 4, 5, 11, 31), (6, 7, 10, 12, 14, 16, 21, 22, 32, 33, 37),
    (8, 13, 17, 18, 23, 24, 25, 26, 27, 34, 38, 39),
    (9, 15, 19, 20, 28, 29, 30, 35, 36, 40),
    (41, 42, 43, 44), (45, 46, 47), (48, 49, 50, 51), (52, 53, 54, 55),
    (56, 57, 58, 59), (60, 61, 62), (63, 64, 65, 66), (67, 68, 69, 70),
    (71, 72, 73), (74, 75, 76, 77), (78, 79, 80, 81), (82, 83, 84, 85),
    (86, 87, 88), (89, 90, 91, 92), (93, 94, 95), (96, 97, 98, 99, 100),
    (101,), (102, 103, 104), (105, 106, 107), (108, 109, 110),
    (111, 112), (113, 114, 115), (116, 117, 118), (119, 120),
    (121, 122), (123, 124, 125), (126, 127), (128, 129, 130),
)


class Library(HTMLParser):
    """Read only the unit headings, checkpoints and lesson links from the guide."""

    def __init__(self):
        super().__init__()
        self.unit = None
        self.units = []
        self.lessons = []
        self.capture = None
        self.words = []
        self.link = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "section" and "data-lessons" in attr:
            self.unit = int(attr["id"].removeprefix("unit-"))
            if self.unit != len(self.units) + 1:
                raise ValueError("The curriculum unit order changed")
        if self.unit and tag in ("a", "h2", "p") and not self.capture:
            self.capture = tag
            self.link = attr.get("href")
            self.words = []

    def handle_data(self, text):
        if self.capture:
            self.words.append(text)

    def handle_endtag(self, tag):
        if tag == "section":
            self.unit = None
        if tag != self.capture:
            return
        body = " ".join("".join(self.words).split())
        self.capture = None
        if tag == "h2":
            self.units.append({"title": body.removeprefix(f"{self.unit}. ")})
        if tag == "p":
            self.units[-1]["checkpoint"] = body.removeprefix("Checkpoint. ")
        if tag == "a":
            self.lessons.append([body, self.link])


def catalog():
    curriculum = (ROOT / "curriculum.html").read_text(encoding="utf-8-sig")
    source, library = Curriculum(), Library()
    for parser in (source, library):
        parser.feed(curriculum)
    if (len(library.units) != UNITS or len(set(source.lessons)) != LESSONS
            or source.lessons != [href for title, href in library.lessons if title]
            or any(not u.get("checkpoint") or not u["title"] for u in library.units)):
        raise ValueError(f"Expected {UNITS} checkpoints and the {LESSONS:,} course lessons in order")
    routes = json.loads((ROOT / "study-routes.json").read_text(encoding="utf-8-sig"))
    paks = {"F": FIRST}
    for (key, stem, count), code, label in zip(PATHS, CODES, LABELS, strict=True):
        route = routes[key]
        guide = stem + "-path.html"
        anchors = Page(ROOT / guide).ids
        if route["id"] + ".html" != guide or len(route["stops"]) != count:
            raise ValueError(f"Review the updated path {key}")
        for i, stop in enumerate(route["stops"], 1):
            anchor = f"stage-{i}"
            if anchor not in anchors or len(stop["lessons"]) != 4:
                raise ValueError(f"Review {guide}#{anchor}")
            paks[f"{code}{i}"] = dict(stop, route=label, source=f"{guide}#{anchor}",
                                      track=stem + "-track")
    levels = [codes.split() for codes in PLAN]
    if (len(STRIPES) != len(MAPS) or not sum(STRIPES[:-1]) < len(levels) <= sum(STRIPES)
            or any(len(level) != 3 for level in levels)
            or sorted(" ".join(PLAN).split()) != sorted(paks)):
        raise ValueError("Check each region and assign each stop to one level")
    for number, units in enumerate(DETOURS, 1):
        for unit in units:
            library.units[unit - 1]["level"] = number
    if len(DETOURS) != len(levels) or sorted(sum(DETOURS, ())) != list(range(1, UNITS+1)):
        raise ValueError("Each unit needs one home level")
    core = [n for pak in paks.values() for n in pak["lessons"]]
    if len(core) != 383 or len(set(core)) != len(core) or not set(core) <= set(range(1, LESSONS+1)):
        raise ValueError("Review the 383 distinct readings")
    # Version-one saves identify paks by code. Keep the original Black Belt at 20.
    main = [code for level in levels[:20] for code in level]
    if (len(main) != 60 or sum(len(paks[k]["lessons"]) for k in main) != 239
            or [k for level in levels[20:24] for k in level] != [f"U{i}" for i in range(1, 13)]
            or [k for level in levels[24:28] for k in level] != [f"V{i}" for i in range(1, 13)]
            or [k for level in levels[28:] for k in level] != [f"W{i}" for i in range(1, 13)]):
        raise ValueError("Review the handoffs at Levels 20, 24 and 28")
    intro = [source.lessons[n - 1] for n in FIRST["lessons"]]
    if intro != ["one-curve.html", "euler-factor.html", "frobenius.html"]:
        raise ValueError("First Class changed")
    return dict(lessons=library.lessons, units=library.units, paks=paks, levels=levels, stripes=STRIPES)


def render_catalog(data):
    # Classic JavaScript lets the map run from disk with no server or fetch.
    lines = ["// Generated by python skillpaks.py --write from curriculum.html and study-routes.json.",
             "const course = {"]
    for key, entries in data.items():
        obj = isinstance(entries, dict)
        lines.append("  " + key + (": {" if obj else ": ["))
        items = entries.items() if obj else enumerate(entries)
        for name, item in items:
            prefix = json.dumps(name) + ": " if obj else ""
            lines.append("    " + prefix + json.dumps(item, ensure_ascii=False) + ",")
        lines.append("  }," if obj else "  ],")
    return "\n".join(lines + ["};", ""])


def cases(name):
    """Read the JSON literals in the two question banks without executing scripts."""
    text = (HERE / f"{name}.js").read_text(encoding="utf-8")
    body = text.split(f"const {name} = ", 1)[1].strip().removesuffix(";")
    return json.loads(body)


def check_cases(data):
    encounters, trials = cases("encounters"), cases("trials")
    expect(set(encounters), set(data["paks"]), "one encounter per SkillPak")
    expect(len(trials), len(PLAN), "trials")
    for i, trial in enumerate(trials, 1):
        if len(trial) != 8 or type(trial[4]) is not int or not all(trial[:4] + trial[5:]):
            raise ValueError(f"Incomplete defense at level {i}")
    for key, (question, answer, hint, explanation) in encounters.items():
        if not all((question, hint, explanation)) or not (type(answer) is int or
                isinstance(answer, list) and len(answer) == len(set(answer)) == 3 and all(answer)):
            raise ValueError(f"Invalid challenge in {key}")
    expect(len({v[0] for v in encounters.values()} | {v[3] for v in trials}),
           len(encounters)+len(trials), "distinct questions")

    # Recompute all integer keys separately. The qualitative explanations still
    # need a teacher's review, particularly when the statement uses a theorem.
    f = eta_product((4, 4, 8, 8), 289)
    a = eta_product((1, 1, 11, 11), 40)
    b = eta_product((1, 23), 59)
    for p in (5, 7, 11, 13, 17, 19, 23, 47, 59):
        expect(f[p], p + 1 - prime_count(p), f"curve and series at {p}")
    expect([prime_count(p) for p in (5, 7, 13)], [8, 8, 8], "three eights")
    expect([recount(p, 2)[0] for p in (5, 7, 13)], [32, 64, 160], "three second counts")
    expect([sum(u*x*x + x*y + v*y*y == 59 for x, y in product(range(-12, 13), repeat=2))
            for u, v in ((1, 6), (2, 3))], [4, 0], "two forms at 59")
    expect([len(cubic_roots(p)) for p in (5, 7, 13, 59)], [1, 1, 0, 3], "cubic cycle types")
    expect(field_factor(5), modular_factor(5, f[5], b[5]), "quartic route comparison")
    expect(field_factor(5), [1, 0, 6, 0, 25], "final denominator")
    expect([reciprocal(field_factor(5), 2)[2], f[25]*b[25]], [-6, -1], "reciprocal and diagonal")
    odd_primes = [p for p in range(3, 60, 2) if all(p % j for j in range(2, isqrt(p)+1))]
    signs = {1: (1, 1), 3: (-1, 1), 5: (1, -1), 7: (-1, -1)}
    expect([sum(prod(u**i for u, i in zip(signs[p % 8], power)) for p in odd_primes)
            for power in [(0, 0), (1, 0), (0, 1), (1, 1)]], [16, -2, -2, -4], "U6 totals")
    expect((prime_count(41), prime_count(41, -11), 42**2-f[41]**2), (32, 52, 1664), "U1")
    expect((probe_values(193)[1], sum(grid(13, 5))), (-14, 2), "U3 and U5")
    survivors = [d for i, d in enumerate([1, -11, 5, -55])
                 if (probe_values(193)[i], probe_values(317)[i]) == (-14, 44)]
    expect(len(survivors), 1, "U12 label")
    def shear(x, y, step, count):
        for _ in range(count):
            x += step*y
        return x

    def fixed(p):
        return sum((x+y) % p == x for x, y in product(range(p), repeat=2))

    def decompose(row):
        result = []
        for probe in [(1, 1, 1), (1, -1, 1), (2, 0, -1)]:
            total = sum(c*w*t for c, w, t in zip(row, (1, 3, 2), probe))
            expect(total % 6, 0, f"integral multiplicity for {row}")
            result.append(total//6)
        return result

    seats = [v**2 for v in (3, 1, 0)]
    expect(decompose((8, 0, -1)), [1, 1, 3], "V6 constituents")
    expect(decompose(seats), [2, 1, 3], "triangle seats")
    expect([len(cubic_roots(p)) for p in (59, 7, 13)], [3, 1, 0], "signal tower input")
    expect(decompose((11, 1, -4)), [1, 0, 5], "all three signals")
    expect(decompose((11, 1, -1)), [2, 1, 4], "omit the last signal")
    expect([shear(x, y, 1, 3) % 3 for x, y in product(range(3), repeat=2)],
           [x for x in range(3) for y in range(3)], "order divides three")
    numeric = {
        "F": f[11], "T1": 3*4, "T2": 3*8+2*5, "T3": 3, "T5": 2*4*3, "T6": 3*3*2//2,
        "P1": len({min(n, 11-n) for n in range(1, 11)}),
        "P2": sum((y*y+(4**3-4)) % 11 == 0 for y in range(11)), "P3": prime_count(19), "P4": f[59],
        "L1": f[17], "L2": -3*2, "L3": 17**2+1-recount(17, 2)[0], "L4": 2*2,
        "A1": 11, "A2": next(d for d in (15, -15) if d % 4 == 1), "A3": 32*7**2,
        "A4": f[49]*f[289], "A6": 2//2, "A7": (-1)**((85-1)//2+(85**2-1)//8), "A8": 2,
        "G1": sum(v*v % 7 == 2 for v in range(7)), "G2": 6, "G4": (-1)**5,
        "G5": recount(7, 2)[0], "G6": -(-1)**3, "G7": (2**2+4)//2,
        "S1": len(lattices(7, 2, True)), "S2": 3**2-6, "S5": 11//gcd(11, 33**2),
        "S6": a[40], "S7": (9**3-1)//(9-1),
        "C1": 8**2-len(lattices(7, 2, False)), "C2": 6//-2, "C3": 2*8-1,
        "C4": (9+1)//2, "C5": (5-2)*3, "C6": 30*(3-1)//5, "C7": 10**2, "C8": 3,
        "R1": (recount(5, 2)[0]-prime_count(5))//2, "R2": -4+3, "R3": len(cubic_roots(7))-1,
        "R4": b[59], "R5": sum(prod(word) == 1 for word in product((-1, 1), repeat=3)),
        "R6": 10//5, "R7": next(i+1 for i in range(6) if 5-2*i < 0),
        "R8": reciprocal(field_factor(7), 2)[2],
        "U1": prime_count(41, -11), "U2": prod((-1, -1, -1)), "U3": prime_count(193, -11),
        "U4": 12//next(j for j in range(1, 13) if pow(3, j, 13) == 1),
        "U5": legendre_count(13, pow(5, -1, 13)), "U6": sum(p % 8 == 7 for p in odd_primes),
        "U8": isqrt(6**2+8**2)-6, "U9": sum(min(k) >= 2 for k in word_counts(9, 4)),
        "U10": sum(a*b == 6 for a, b in product([-2, -2, 3], [-3, 2, 2])), "U12": survivors[0],
        "V1": shear(5, 3, -2, 6), "V2": sum(-x + 5*y == -x for x, y in [(1, 0), (0, 1)]),
        "V4": (1 + (1 + 6*3))//2, "V5": (-1)**((4-1)//3),
        "V6": decompose((8, 0, -1))[2], "V7": sum(gcd(k, 3) == 1 for k in range(3)),
        "V8": sum(d for d in (1, 2, 2, 4) if 2 % d == 0) - 1,
        "V10": fixed(2), "V11": (1, 1, -1, 1, -1).count(1),
        "W1": sum(375%5**i == 0 for i in range(1, 5)),
        "W2": next(x for x in range(1, 25, 5) if (x*x-11)%25 == 0),
        "W3": 2**2-5*3**2, "W4": -207//3**2, "W5": sum(q-1 for q in (6, 3, 3, 1)),
        "W7": (15*22-1)//7%7, "W8": (-4)%3, "W9": -(-3)%5,
        "W10": 1 if 19*pow(2, -1, 7)%7 in {n*n%7 for n in range(1, 7)} else -1,
        "W12": 7+3**2,
    }
    expect({k: r[1] for k, r in encounters.items() if type(r[1]) is int}, numeric, "integer keys")
    expect((74**2-f[73]**2, probe_values(73)[1], sum(grid(17, 3)),
            legendre_count(17, 6)), (5440, -6, 6, 12), "first two seminar trials")
    forecasts = [z for x, y, z in zip(probe_values(197), probe_values(409), probe_values(353))
                 if (x, y) == (2, -6)]
    expect(len(forecasts), 1, "unique sealed forecast")
    # Independent inputs for the Harbor of Bells. Check the longer defense as well.
    changes = [d for d in range(27) if (d*d+2)%27 == 0 and d%3 == 1]
    expect(changes, [22], "Tide house, specified branch")
    expect([sum((x*x-63)%m == 0 for x in range(m)) for m in (3, 9, 27)], [1, 3, 6],
           "Tide house, multiple root")
    expect([(u, (2*u)%3) for u in range(3) if (u*u-7)%3 == 0], [(1, 2), (2, 1)],
           "Tide house, two simple branches after rescaling")
    order, dims = [4, 4, 2, 2, 1], [2, 2, 3, 3, 5]
    numerator = sum((5-d)*q for d, q in zip(dims, order, strict=True))
    expect((numerator, numerator-4*(5-dims[0])), (32, 20), "Foundry, total and Swan numerators")
    expect((7**(-1%3), 7**(1%3)), (49, 7), "Bell arch, degree three")
    residues = {x*x%19 for x in range(1, 19)}
    expect((residues, -2*pow(5, -1, 19)%19),
           ({1, 4, 9, 16, 6, 17, 11, 7, 5}, 11), "Chart hall, signed unit")
    trial_keys = [
        f[13], 2*3, 3*5, prime_count(47), f[13]**2-14, 0, 0, 32*15**2,
        (-1)**((77-1)//2+(77**2-1)//8), sum(y*y % 5 == 2 for y in range(5)),
        recount(13, 2)[0], ((4-7)**2-(10-15))//2, len(lattices(3, 2, False)),
        5, 9*10+1, 8//2, (4-1)*2, (recount(7, 2)[0]-prime_count(7))//2,
        len(cubic_roots(13))-1, field_factor(5)[2],
        prime_count(73, -11), legendre_count(17, 3), 12+isqrt(9**2+12**2), forecasts[0],
        shear(0, 1, 3, 4), decompose(seats)[2], decompose((11, 1, -4))[2], 3**2 - fixed(3),
        changes[0], numerator//4, sum(d%2 == 0 for d in [0, 1, 2, -1, -2]),
        2*pow(5, -1, 19)%19,
    ]
    expect([t[4] for t in trials], trial_keys, "trial keys")
    print(f"Checked {len(numeric)} integer encounters, {len(encounters)-len(numeric)} choice formats "
          f"and {len(trials)} trial keys.")


def check_assets(data):
    for name in ASSETS:
        path = HERE / name
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"Missing pilot asset {name}")
        if name.endswith(".webp") and path.read_bytes()[8:12] != b"WEBP":
            raise ValueError(f"Expected WebP artwork for {name}")
    for href in Page(HERE / "index.html").links:
        link = urlsplit(href)
        path = (HERE / (link.path or "index.html")).resolve()
        if link.scheme or link.netloc or not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Broken pilot entry link {href}")
        if link.fragment and link.fragment not in Page(path).ids:
            raise ValueError(f"Unknown link destination {href}")
    for pak in data["paks"].values():
        for number in pak["lessons"]:
            if "track" in pak:
                path = ROOT / data["lessons"][number - 1][1]
                if pak["track"] not in Page(path).ids:
                    raise ValueError(f"Missing study navigation in {path.name}")


def stage_pilot(directory):
    """Add the pilot to the hosted site only. Leave the course archive intact."""
    check()
    for name in ASSETS:
        source = HERE / name
        target = directory / "skillpaks" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if name.endswith(".webp"):
            target.write_bytes(source.read_bytes())
        else:
            target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    home = directory / "index.html"
    text = home.read_text(encoding="utf-8")
    anchor = 'Oral seminar guide</a>'
    expect(text.count(anchor), 1, "pilot launch location")
    launch = ' · <a href="skillpaks/">Play SkillPaks · 32-level pilot</a>'
    home.write_text(text.replace(anchor, anchor + launch), encoding="utf-8", newline="\n")
    print(f"Staged the optional SkillPaks pilot with {len(ASSETS)} files.")


def check():
    data = catalog()
    expected = render_catalog(data)
    if not CATALOG.is_file() or CATALOG.read_text(encoding="utf-8") != expected:
        raise SystemExit("SkillPaks catalog out of date. Run python skillpaks.py --write.")
    check_assets(data)
    check_cases(data)
    print("32 levels, 96 SkillPaks, 383 main readings and 130 detours across 1,300 lessons.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh catalog.js")
    args = parser.parse_args()
    if args.write:
        CATALOG.write_text(render_catalog(catalog()), encoding="utf-8", newline="\n")
    check()


if __name__ == "__main__":
    main()
