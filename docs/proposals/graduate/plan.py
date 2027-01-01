"""Check the draft graduate syllabus and render its standalone, offline map."""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from html import escape as esc
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SITE = "https://giodl73-repo.github.io/TENSOR/"
TRACK = {"M": "Math", "L": "Lean", "R": "Research"}
VOLUMES = "XII XIII XIV XV XVI XVII XVIII XIX XX".split()
MIX = [(6, 3, 1)] * 3 + [(5, 3, 2)] * 4 + [(4, 3, 3), (3, 3, 4)]
BANDS = [("Red", 25, 28), ("Copper", 29, 34), ("Teal", 35, 40),
         ("Amber", 41, 48), ("Indigo", 49, 54), ("Platinum", 55, 60)]
HANDOFFS = [(1101, 1200), (1201, 1340), (1341, 1500),
            (1501, 1700), (1701, 1850), (1851, 2000)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_plan():
    return json.loads((HERE / "plan.json").read_text(encoding="utf-8"))


def belt_for(plan, number):
    return next(b for b in plan["belts"] if b["first"] <= number <= b["last"])


def bounds(level):
    return level["units"][0]["unit"] * 10 - 9, level["units"][-1]["unit"] * 10


def course_links(plan):
    """Resolve every refresher against the real curriculum, even in a local file."""
    sys.path.insert(0, str(ROOT))
    from check_lessons import Curriculum
    course = Curriculum()
    course.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    require(len(course.lessons) >= 1300, "Missing graduate course lessons")
    links = {i: SITE + course.lessons[i - 1] for i in range(1101, 1301)}
    for book in plan["books"]:
        require(len(set(book["review"])) == len(book["review"]) == 3, "Expect three refreshers")
        for n in book["review"]:
            require(1 <= n <= min(1100, len(course.lessons)), f"Invalid refresher {n}")
            page = course.lessons[n - 1]
            require((ROOT / page).is_file(), f"Missing refresher {page}")
            links[n] = SITE + page
    for level in plan["levels"]:
        n = level["revisit"]["prior"]
        require(1 <= n <= min(1100, len(course.lessons)), f"Invalid return lesson {n}")
        page = course.lessons[n - 1]
        require((ROOT / page).is_file(), f"Missing return lesson {page}")
        links[n] = SITE + page
    return links


def validate(plan):
    levels, belts, books = (plan[k] for k in ("levels", "belts", "books"))
    require([b["roman"] for b in books] == VOLUMES, "Expected volumes XII to XX")
    require([(b["color"], b["first"], b["last"]) for b in belts] == BANDS, "Belt ranges changed")
    require([l["number"] for l in levels] == list(range(25, 61)), "Expected levels 25 to 60")
    for b, span in zip(belts, HANDOFFS):
        require((bounds(levels[b["first"] - 25])[0], bounds(levels[b["last"] - 25])[1]) == span,
                f"Wrong lesson handoff for {b['color']}")
        require(all(re.fullmatch("#[0-9a-f]{6}", b[k]) for k in ("ink", "tint")), "Invalid palette")
    for book in books:
        require(book["sources"] and all(urlsplit(url).scheme == "https" and urlsplit(url).netloc
                                      and label for label, url in book["sources"]), "Reading link missing")
    require([u["unit"] for l in levels for u in l["units"]] == list(range(111, 201)), "Unit order")
    for items, key in ((levels, "trial"), (levels, "title"), (books, "title"),
                       ([l["revisit"] for l in levels], "question"),
                       ([u for l in levels for u in l["units"]], "title"),
                       ([p for l in levels for p in l["paks"]], "title")):
        require(len({item[key].strip().casefold() for item in items if item[key].strip()}) == len(items),
                f"Missing or duplicate {key}")
    activities, selected, objectives = {}, [], set()
    for level in levels:
        n = level["number"]
        start, end = bounds(level)
        require(end - start + 1 in (20, 30) and (start - 1) // 100 == (end - 1) // 100,
                f"L{n} must belong to one volume and cover two or three units")
        for unit in level["units"]:
            u, lessons = unit["unit"], unit["lessons"]
            require(len(lessons) == 10 and lessons[-1].startswith("R "), f"Unit {u} needs a workshop")
            for number, line in enumerate(lessons, u * 10 - 9):
                track, _, title = line.partition(" ")
                require(track in TRACK and title.strip() and title == title.strip(), f"Bad lesson {number}")
                require(title.casefold() not in objectives, f"Repeated objective {number}")
                objectives.add(title.casefold())
                activities[number] = track
            counts = Counter(s[0] for s in lessons)
            require(tuple(counts[c] for c in TRACK) == MIX[(u - 111) // 10], f"Unit {u} activity mix")
        require(len(level["paks"]) == 3, f"L{n} needs three SkillPaks")
        readings = [i for pak in level["paks"] for i in pak["readings"]]
        require(readings == sorted(set(readings)) and all(start <= i <= end for i in readings),
                f"L{n} readings must be unique, in order and within this level")
        for pak in level["paks"]:
            ids = pak["readings"]
            require(len(ids) == 4 and {"M", "L"} <= {activities[i] for i in ids},
                    f"L{n} {pak['title']} needs four readings with math and Lean")
        require(any(activities[i] == "R" for i in readings), f"L{n} needs research on its short route")
        selected.extend(readings)
    require(list(activities) == list(range(1101, 2001)), "Lesson coverage")
    require(Counter(activities.values()) == dict(M=450, L=270, R=180), "Full activity split")
    require(Counter(activities[i] for i in selected) == dict(M=216, L=130, R=86), "SkillPak split")
    return course_links(plan)


def palette(belt):
    return f'--ink:{belt["ink"]};--tint:{belt["tint"]}'


def stripes(total, earned):
    return '<span class="stripes" aria-hidden="true">' + ''.join(
        f'<i class="{"earned" if i < earned else ""}"></i>' for i in range(total)) + '</span>'


def region_card(belt, span):
    first, last = belt["first"], belt["last"]
    color, total = belt["color"], last - first + 1
    return f"""
<a href="#level-{first}" class="region" style="{palette(belt)}" data-belt="{color}"
   data-first="{first}" data-last="{last}" aria-label="Explore {color}, levels {first} to {last}, {total} stripes">
  <div class="ribbon"><b>{color}</b>{stripes(total, total)}<span>{total} stripes</span></div>
  <div class="region-info">
    <span class="meta">L{first}–{last} · {span[0]}–{span[1]}</span>
    <h3>{esc(belt['region'])}</h3>
    <p>{esc(belt['question'])}</p>
    <span class="enter">Explore {color} <span aria-hidden="true">→</span></span>
  </div>
</a>"""


def unit_html(unit, assignments, links):
    u, rows = unit["unit"], []
    for i, lesson in enumerate(unit["lessons"], u * 10 - 9):
        kind, objective = lesson.split(" ", 1)
        tag = '<small>Volume defense</small>' if i % 100 == 0 else (
            '<small>Workshop</small>' if i % 10 == 0 else '')
        pak = assignments.get(i, "")
        text = esc(objective)
        if i in links:
            text = f'<a class="live-lesson" href="{esc(links[i])}">{text}</a>'
        badge = f'<span class="pak">Pak {pak}</span>' if pak else ''
        rows.append(f'<li class="lesson" id="lesson-{i}" data-n="{i}" data-kind="{kind}" '
                    f'data-pak="{pak}" tabindex="-1"><a class="num" href="#lesson-{i}">{i}</a>'
                    f'<span class="kind">{TRACK[kind]}</span><span class="objective">{text}'
                    f'{tag}</span>{badge}</li>')
    return (f'<section class="unit"><h5>Unit {u} <span>{esc(unit["title"])}</span></h5>'
            f'<ol start="{u * 10 - 9}">' + "\n".join(rows) + '</ol></section>')


def level_html(level, plan, links):
    n = level["number"]
    b, (start, end) = belt_for(plan, n), bounds(level)
    earned, total = n - b["first"] + 1, b["last"] - b["first"] + 1
    color = b["color"]
    prior = level["revisit"]["prior"]
    paks, assigned = [], {}
    for k, pak in enumerate(level["paks"], 1):
        readings = ' '.join(f'<a href="#lesson-{i}">{i}</a>' for i in pak["readings"])
        paks.append(f'<div><span>SkillPak {k}</span><b>{esc(pak["title"])}</b>{readings}</div>')
        assigned.update({i: k for i in pak["readings"]})
    units = "\n".join(unit_html(u, assigned, links) for u in level["units"])
    graduation = f'<strong>{color} graduation</strong> {esc(b["outcome"])}' if n == b["last"] else ""
    next_step = f'<a href="#level-{n+1}">Level {n+1} →</a>' if n < 60 else '<a href="#defense">Defense checklist →</a>'
    initial = " open" if n == 25 else ""
    return f"""<details class="level" id="level-{n}" style="{palette(b)}" data-level="{n}" data-color="{color}"{initial}>
  <summary>
    <span class="level-no">L{n}</span>
    <span class="level-name"><b>{esc(level['title'])}</b><span>{start}–{end} · {end-start+1} lessons</span></span>
    <span class="belt-progress">{stripes(total, earned)}<span>{color} {earned}/{total}</span></span>
    <span class="marker" aria-hidden="true"></span>
  </summary>
  <div class="inside">
    <p class="revisit"><a href="{esc(links[prior])}">Revisit lesson {prior} ↗</a> {esc(level["revisit"]["question"])}</p>
    <div class="trial"><span class="meta">Trial for stripe {earned} of {total} · {n*100:,} XP after passing</span>
      <p>{esc(level['trial'])}</p></div>
    <div class="paks">{''.join(paks)}</div>
    {units}
    <div class="after"><p>{graduation}</p><nav><a href="#catalog">Back to filters ↑</a>{next_step}</nav></div>
  </div>
</details>"""


def volume_html(plan, k, links):
    book = plan["books"][k]
    start = 1101 + 100*k
    m, l, r = MIX[k]
    levels = [lv for lv in plan["levels"] if start <= bounds(lv)[0] < start + 100]
    readings = ' · '.join(f'<a href="{esc(links[i])}">Lesson {i}</a>' for i in book["review"])
    sources = "".join(f'<li><a href="{esc(url)}">{esc(label)} ↗</a></li>' for label, url in book["sources"])
    return f"""<section class="volume" data-book="{k+12}" id="volume-{k+12}">
  <div class="book">
    <span class="meta">Volume {book['roman']} · {start}–{start+99}</span>
    <h3>{esc(book['title'])}</h3>
    <p>{esc(book['question'])}</p>
    <div class="mix"><span>{m*10} Math</span><span>{l*10} Lean</span><span>{r*10} Research</span></div>
    <details class="primer">
      <summary>Readiness check, defense and sources</summary>
      <p><strong>Try first</strong> {esc(book['warmup'])}</p>
      <p><strong>Refresh</strong> {readings}</p>
      <p><strong>At {start+99}</strong> {esc(book['defense'])}</p>
      <h4>Further reading <small>Online</small></h4><ul>{sources}</ul>
    </details>
  </div>
  {''.join(level_html(lv, plan, links) for lv in levels)}
</section>"""


def render(plan, links):
    def options(items):
        return ''.join(f'<option value="{val}">{esc(label)}</option>' for val, label in items)

    parts = {
        "STYLE": (HERE / "map.css").read_text(encoding="utf-8").strip(),
        "LEAN": esc((HERE / "Shear.lean").read_text(encoding="utf-8")),
        "SCRIPT": (HERE / "map.js").read_text(encoding="utf-8").strip(),
        "REGIONS": "".join(region_card(b, s) for b, s in zip(plan["belts"], HANDOFFS)),
        "BELTS": options((b["color"], b["color"]) for b in plan["belts"]),
        "VOLUMES": options((k, f'{b["roman"]} · {b["title"]}') for k, b in enumerate(plan["books"], 12)),
        "LEVELS": options((l["number"], f'L{l["number"]} · {l["title"]}') for l in plan["levels"]),
        "BOOKS": "\n".join(volume_html(plan, k, links) for k in range(9)),
    }
    template = (HERE / "map.html.in").read_text(encoding="utf-8")
    for key, value in parts.items():
        token = "{{" + key + "}}"
        require(template.count(token) == 1, "Missing template slot " + key)
        template = template.replace(token, value)
    return template


class LinkAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs = set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            require(a["id"] not in self.ids, f'Duplicate ID {a["id"]}')
            self.ids.add(a["id"])
        if "href" in a:
            self.hrefs.add(a["href"])


def audit_rendered(html):
    audit = LinkAudit()
    audit.feed(html)
    for href in audit.hrefs:
        if href.startswith(SITE):
            require((ROOT / href[len(SITE):]).is_file(), f"Unknown TENSOR reading {href}")
        elif not href.startswith("https://"):
            require(href.startswith("#") and href[1:] in audit.ids, f"Missing target {href}")
    for label, ids in (("lesson", range(1101, 2001)), ("level", range(25, 61)), ("volume", range(12, 21))):
        require({s for s in audit.ids if s.startswith(label + "-")} ==
                {f"{label}-{i}" for i in ids}, f"Rendered {label} IDs disagree")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Rebuild index.html after validating the data")
    args = parser.parse_args()
    plan = read_plan()
    html = render(plan, validate(plan))
    audit_rendered(html)
    target = HERE / "index.html"
    if args.write:
        target.write_text(html, encoding="utf-8", newline="\n")
    require(target.read_text(encoding="utf-8") == html, "Map is stale. Run plan.py --write")
    print("Live lessons 1101-1300. Planned 1301-2000. 9 volumes, 6 belts, 36 trials, 90 workshops, 27 refreshers, 36 return links.")
    print("1101-2000 in order. Math / Lean / research 450 / 270 / 180.")
    print("108 SkillPaks. 432 distinct readings 216 / 130 / 86. Standalone HTML agrees.")


if __name__ == "__main__":
    main()
