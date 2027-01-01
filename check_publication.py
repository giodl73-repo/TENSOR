"""Verify asset bytes, route order, references and fallbacks in a TENSOR export."""

import argparse
import json
import re
from collections import Counter
from hashlib import sha256
from pathlib import Path

from bs4 import BeautifulSoup

from check_lessons import Curriculum, LESSONS, ROOT, UNITS
from check_study import PATHS


def check_markdown(work, section, md, rendition, applied):
    """Keep in-reader links usable when a learner switches to the text edition."""
    ids = list(dict.fromkeys(re.findall(r"\]\(/#collection=tensor&kind=markdown&id=([^)]+)\)", md)))
    links = rendition["links"]
    if section == "Routes":
        # Related reading and lesson order have different meanings in a route.
        steps = [i for i in ids if i.startswith("tensor.lesson.")]
        related = [i for i in ids if i.startswith("tensor.route.")]
        if steps != links or related != rendition.get("related", []) or len(ids) != len(steps)+len(related):
            raise ValueError(f"Markdown route disagrees with the checklist or related reading in {work}")
    elif section == "Lessons" or applied:
        if ids != links:
            raise ValueError(f"Markdown and portable reading links disagree in {work}")


def check_comparison(work, source, md, live, still):
    """Keep the earlier worked comparisons available in every reading format."""
    def plain(node):
        return " ".join(node.get_text(" ", strip=True).split())

    def cases(node):
        return [plain(p) for p in node.select(".source-case")]

    expected = cases(source)
    readings = source.select('a[href*="/openai/math/"]')
    if not expected or not readings:
        raise ValueError(f"Missing source comparison or reading in {work}")
    text = " ".join(md.replace("**", "").split())
    if any(case not in text for case in expected):
        raise ValueError(f"Missing comparison in the text edition of {work}")
    if any(f"]({a['href']})" not in md for a in readings):
        raise ValueError(f"Missing comparison citation in the text edition of {work}")
    # Portable HTML keeps the citation titles. The Markdown edition carries the URLs.
    for name, main in (("interactive", live), ("script-free", still)):
        body = plain(main)
        if cases(main) != expected or any(plain(a) not in body for a in readings):
            raise ValueError(f"Changed comparison or citation in the {name} edition of {work}")


def check_lesson(work, doc, rendition, md, figures, is_new):
    source = ROOT / (work.removeprefix("tensor.lesson.") + ".html")
    original = source.read_bytes().replace(b"\r\n", b"\n")
    digest = sha256(original).hexdigest()
    if digest != rendition["source_sha256"]:
        raise ValueError(f"Stale edition for {work}")
    live, still = doc.select_one("main[data-folio-live]"), doc.select_one("noscript main")
    if not live or not still:
        raise ValueError(f"Missing interactive or script-free edition in {work}")
    comparison = b'class="source-case"' in original
    correspondence = "correspondence" in live.get("class", [])
    if comparison or correspondence:
        source_doc = BeautifulSoup(original.decode("utf-8-sig"), "html.parser")
    if comparison:
        check_comparison(work, source_doc, md, live, still)
    if correspondence:
        sources = source_doc.select("main footer > p:not([data-standalone]) a[href]")
        excerpt = source_doc.select_one("pre.seminar-lean code")
        if excerpt:
            code = excerpt.get_text()
            proof = source_doc.select_one('a[download][href^="proofs/"]')
            if (not proof or proof["href"] not in {"proofs/Seminar.lean", "proofs/Recovery.lean", "proofs/Reciprocity.lean"}
                    or code not in md or proof["href"] not in md):
                raise ValueError(f"Missing Lean proof or source in the text edition of {work}")
            for main in (live, still):
                block = main.select_one("pre.seminar-lean code")
                if not block or block.get_text() != code:
                    raise ValueError(f"Changed Lean proof in the portable edition of {work}")
        titles = [a.get_text(" ", strip=True) for a in sources]
        if not titles or any(a["href"] not in md for a in sources):
            raise ValueError(f"Missing reading links in the text edition of {work}")
        for main in (live, still):
            items = [li.get_text(" ", strip=True) for li in main.select("footer .lesson-sources li")]
            if items != titles:
                raise ValueError(f"Check the source list for {work}")
    inline = {a["data-folio-link"] for a in live.select("a[data-folio-link]")}
    if inline != set(rendition["links"]):
        raise ValueError(f"HTML and catalog links disagree in {work}")
    if b'class="second-case"' in original:
        for main in (live, still):
            if (len(main.select("svg")) != 2 or not main.select_one(".second-case figcaption")
                    or not main.select_one(".second-case details.explain p")
                    or main.select_one("details[open]")):
                raise ValueError(f"Incomplete foundation comparison in {work}")
        if len(figures) != 2 or "**Check your reasoning**" not in md:
            raise ValueError(f"Text edition lacks the second example in {work}")
    if live.select_one(".static-answer"):
        if not still.select_one(".static-answer:not([hidden])") or still.select_one("fieldset"):
            raise ValueError(f"Missing script-free result in {work}")
    if not is_new:
        return
    for main in (live, still):
        if (len(main.select("svg")) != len(figures) or len(main.select("math")) != 1 or
                not main.select_one("details.solution p") or main.select_one("details[open]")):
            raise ValueError(f"Missing image, formula or solution in {work}")
    if md.count(chr(96)*3+"math") != 1 or md.count("**Worked answer**") != 1:
        raise ValueError(f"Text edition incomplete for {work}")


def compare_edition(path, rows):
    """Keep saved work and route identities meaningful across volume additions."""
    previous = json.loads(path.read_text(encoding="utf-8-sig"))
    old_rows = previous["rows"]
    if previous["schema"] != "folio.drive-markdown.v1" or not old_rows:
        raise ValueError("Expected a previous TENSOR catalog")
    current = {row["work_id"]: row for row in rows}
    if len({row["work_id"] for row in old_rows}) != len(old_rows):
        raise ValueError("The previous catalog repeats a work identity")
    old_lessons = [r["work_id"] for r in old_rows if r["section"] == "Lessons"]
    lessons = [r["work_id"] for r in rows if r["section"] == "Lessons"]
    if not old_lessons or lessons[:len(old_lessons)] != old_lessons:
        raise ValueError("The previous lesson order changed")
    count = 0
    for row in old_rows:
        key = row["work_id"]
        if key not in current or current[key]["section"] != row["section"]:
            raise ValueError(f"Removed or reclassified work: {key}")
        if row["section"] == "Routes":
            if row["portable_html"]["links"] != current[key]["portable_html"]["links"]:
                raise ValueError(f"Previous route order changed: {key}")
            count += 1
    print(f"Preserved {len(old_rows)} earlier IDs and {count} route sequences.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drive-folder", type=Path, required=True)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--previous-catalog", type=Path, help="Check earlier identities and route order")
    args = parser.parse_args()
    root = args.drive_folder.resolve()
    catalog = json.loads(args.catalog.read_text(encoding="utf-8-sig"))
    rows = catalog["rows"]
    counts = Counter(row["section"] for row in rows)
    # Each 48-lesson path needs two checklists under the 40-link cap.
    if catalog["schema"] != "folio.drive-markdown.v1" or counts != {
            "Lessons": LESSONS, "Concepts": LESSONS, "Routes": UNITS + 1 + len(PATHS) + 3}:
        raise ValueError(f"Unexpected schema or counts: {counts}")
    known = {row["work_id"] for row in rows}
    if len(known) != len(rows):
        raise ValueError("Duplicate work identity")
    if args.previous_catalog:
        compare_edition(args.previous_catalog, rows)
    curriculum = Curriculum()
    curriculum.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    lesson_ids = ["tensor.lesson." + Path(name).stem for name in curriculum.lessons]
    if [r["work_id"] for r in rows if r["section"] == "Lessons"] != lesson_ids:
        raise ValueError("Lesson order in catalog differs from the curriculum")
    # Volume II introduced Apply links. Volume IV added worked examples on the cards.
    applications = set(lesson_ids[100:])
    illustrated = set(lesson_ids[300:])
    route_data = json.loads((ROOT / "study-routes.json").read_text(encoding="utf-8"))
    sequences = {"tensor.route." + unit["id"]: lesson_ids[10*unit["unit"]-10:10*unit["unit"]]
                 for unit in route_data["units"]}
    for key, _, _ in PATHS:
        path = route_data[key]
        steps = [lesson_ids[n-1] for stop in path["stops"] for n in stop["lessons"]]
        if key in ("synthesis_path", "recovery_path", "reciprocity_path"):
            if len(steps) != 48 or len(set(steps)) != 48:
                raise ValueError(f"Expected twelve distinct groups of four on {key}")
            sequences["tensor.route." + key.removesuffix("_path") + "-defense"] = steps[24:]
            steps = steps[:24]
        sequences["tensor.route." + path["id"]] = steps
    actual = set()
    assets = Counter()
    refs = {}

    def verify(record, kind):
        path = (root / record["path"]).resolve()
        if not path.is_relative_to(root):
            raise ValueError(f"Invalid path {path}")
        data = path.read_bytes()
        digest = sha256(data).hexdigest()
        if (len(data) != record["bytes"] or digest != record["sha256"] or
                not path.stem.endswith(digest[:16])):
            raise ValueError(f"Asset does not match its binding: {path}")
        assets[kind] += 1
        return data

    for row in rows:
        work = row["work_id"]
        md = verify(row, "Markdown").decode("utf-8")
        rendition = row["portable_html"]
        data = verify(rendition, "HTML")
        if rendition["schema"] != "folio.lesson-html.v1" or len(data) > 2*1024*1024:
            raise ValueError(f"Invalid HTML edition in {work}")
        doc = BeautifulSoup(data.decode("utf-8"), "html.parser")
        if doc.select_one('script[src], link, iframe, base, embed, form, [data-standalone]'):
            raise ValueError(f"Unexpected external resource or standalone control in {work}")
        for field in ("links", "related"):
            targets = rendition.get(field, [])
            if len(targets) > 40 or len(set(targets)) != len(targets) or set(targets) - known:
                raise ValueError(f"Invalid {field} list in {work}")
        links = rendition["links"]
        refs[work] = set(links)
        applied = row["section"] == "Concepts" and not refs[work].isdisjoint(applications)
        check_markdown(work, row["section"], md, rendition, applied)
        covers = row.get("cover_images", {})
        if row["section"] in ("Lessons", "Routes") and set(covers) != {"full", "thumbnail"}:
            raise ValueError(f"Missing cover pair in {work}")
        for variant, image in covers.items():
            verify(image, variant)
        figures = row.get("inline_images", {})
        for relative, image in figures.items():
            verify(image, "PNG")
            if relative not in md:
                raise ValueError(f"Unused figure {relative} in {work}")
        if row["section"] == "Lessons":
            check_lesson(work, doc, rendition, md, figures, work in lesson_ids[100:])
        elif applied and not refs[work].isdisjoint(illustrated):
            if not doc.select_one("main section h2") or "## Example" not in md:
                raise ValueError(f"Missing worked example in {work}")
        elif row["section"] == "Routes":
            if not rendition.get("sequence") or not links or set(links) - set(lesson_ids):
                raise ValueError(f"Invalid lesson checklist in {work}")
            if work in sequences and links != sequences[work]:
                raise ValueError(f"Route order disagrees with the study guide in {work}")
            actual.update(links)
    routes = {r["work_id"]: r["portable_html"] for r in rows if r["section"] == "Routes"}
    for pair in ("synthesis", "recovery", "reciprocity"):
        first, second = f"tensor.route.{pair}-path", f"tensor.route.{pair}-defense"
        for name, other in ((first, second), (second, first)):
            if other not in routes[name].get("related", []):
                raise ValueError(f"Missing link between {pair} checklists in {name}")
    if set(sequences) - known or actual != set(lesson_ids):
        raise ValueError("Missing route or lesson outside the route network")
    linked = {key for key, links in refs.items()
              if key.startswith("tensor.concept.") and links & applications}
    if len(linked) != LESSONS - 100:
        raise ValueError(f"Expected {LESSONS - 100} concepts with application links")
    for concept in linked:
        if len(refs[concept]) != 1 or any(concept not in refs[lesson] for lesson in refs[concept]):
            raise ValueError(f"New concept lacks a reciprocal lesson link: {concept}")
    print(f"Verified {len(known)} works, {sum(assets.values())} asset bindings and "
          f"{len(actual)} lessons in ordered routes. {dict(assets)}")


if __name__ == "__main__":
    main()
