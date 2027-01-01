"""Adversarial plan checks, with optional read-back of the PDF and local Lean example."""
import argparse
import re
import subprocess
from collections import Counter
from pathlib import Path
from tempfile import NamedTemporaryFile

from plan import HERE, ROOT, audit_rendered, bounds, read_plan, require, validate


def reject(f, reason):
    try:
        f()
    except ValueError as error:
        require(reason in str(error), f"Expected {reason}, got {error}")
        return
    raise AssertionError(f"Accepted a broken example: {reason}")


def check_rejections():
    # Mutate only fresh in-memory copies. None of these reach the course or map.
    for reason, mutate in [
        ("Belt ranges", lambda p: p["belts"][1].update(last=32)),
        ("Unit order", lambda p: p["levels"][0]["units"][1].update(unit=111)),
        ("Repeated objective", lambda p: p["levels"][0]["units"][0]["lessons"].__setitem__(
            1, p["levels"][0]["units"][0]["lessons"][0])),
        ("needs a workshop", lambda p: p["levels"][-1]["units"][-1]["lessons"].pop()),
        ("activity mix", lambda p: p["levels"][0]["units"][0]["lessons"].__setitem__(0, "L Try this")),
        ("unique, in order", lambda p: p["levels"][0]["paks"][0].update(readings=[1100,1102,1103,1104])),
        ("unique, in order", lambda p: p["levels"][0]["paks"][1].update(readings=[1104,1106,1108,1110])),
        ("math and Lean", lambda p: p["levels"][0]["paks"][1].update(readings=[1105,1107,1108,1110])),
        ("needs research", lambda p: p["levels"][0]["paks"][1].update(readings=[1105,1106,1108,1109])),
        ("Invalid return lesson", lambda p: p["levels"][0]["revisit"].update(prior=1101)),
        ("Invalid refresher", lambda p: p["books"][0].update(review=[229,1072,1101])),
        ("duplicate trial", lambda p: p["levels"][-1].update(trial="")),
    ]:
        plan = read_plan()
        mutate(plan)
        reject(lambda: validate(plan), reason)
    html = (HERE / "index.html").read_text(encoding="utf-8")
    reject(lambda: audit_rendered(html.replace('id="lesson-1101"', 'id="lesson-1102"')), "Duplicate ID")
    reject(lambda: audit_rendered(html.replace('href="#lesson-1101"', 'href="#lesson-2001"')), "Missing target")
    print("Rejected 12 invalid plans and 2 broken maps.")


def check_pdf(filename, plan, links):
    from pypdf import PdfReader
    pdf = PdfReader(filename)
    require(len(pdf.pages) == len(pdf.outline) == 12, "Expected 12 bookmarked pages")
    pages = [re.sub(r"\s+", " ", page.extract_text()) for page in pdf.pages]
    require("1101-1300" in pages[0] and "Copper V at Level 33" in pages[0]
            and "lesson 1301" in pages[0], "Check the handoff to Volume XIV")
    urls = []
    for page in pdf.pages:
        for ref in page.get("/Annots", []):
            action = ref.get_object().get("/A", {})
            if action.get("/URI", "").startswith("https://giodl73-repo.github.io/TENSOR/"):
                urls.append(action["/URI"])
    expected = [links[i] for b in plan["books"] for i in b["review"]]
    expected += [links[l["revisit"]["prior"]] for l in plan["levels"]]
    require(Counter(urls) == Counter(expected), "PDF reading destinations have changed")
    for level in plan["levels"]:
        page = pages[(bounds(level)[0]-1101)//100+1]
        label = "L" + str(level["number"])
        require(label in pages[-1], f"Missing stripe box for {label}")
        for phrase in [label, level["title"], level["trial"],
                       *(u["title"] for u in level["units"]),
                       *(p["title"] for p in level["paks"]),
                       *(" · ".join(map(str, p["readings"])) for p in level["paks"])]:
            require(phrase.replace("–", "-").replace("—", "-") in page, "Missing in guide: " + phrase)
    print("PDF has 12 bookmarks, 36 trials, 90 unit titles, 108 SkillPaks, 432 readings and 63 course links.")


def check_lean(binary):
    def run(*args):
        return subprocess.run([binary, *args], encoding="utf-8", stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, cwd=ROOT, timeout=120)

    source = HERE / "Shear.lean"
    print(run("--version").stdout.strip())
    result = run(str(source))
    require(result.returncode == 0 and "sorryAx" not in result.stdout, result.stdout)
    for name in ["same_reading", "fixed_line", "no_equivariant_section"]:
        require(f"'TensorPreview.{name}' depends on axioms: [propext]" in result.stdout, result.stdout)
    require("'TensorPreview.different_actions' does not depend on any axioms" in result.stdout, result.stdout)
    contents = source.read_text(encoding="utf-8")
    wrong = contents.replace("shear (0, 1) ≠ id (0, 1)", "shear (0, 1) = id (0, 1)")
    require(contents != wrong, "Missing negative control")
    with NamedTemporaryFile("w", suffix=".lean", delete_on_close=False, encoding="utf-8") as temp:
        temp.write(wrong)
        temp.close()
        bad = run(temp.name)
        require(bad.returncode != 0 and "shear (0, 1) = id (0, 1)" in bad.stdout
                and "is false" in bad.stdout, bad.stdout)
    print("Local integer shear proof and four axiom reports OK. Lean rejected the false equal-action claim.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--pdf", action="store_true", help="Verify the guide using pypdf")
    cli.add_argument("--lean", type=Path, help="Full path to a local Lean 4.34.1 executable")
    args = cli.parse_args()
    plan = read_plan()
    links = validate(plan)
    check_rejections()
    if args.pdf:
        check_pdf(ROOT / "output/pdf/graduate-roadmap.pdf", plan, links)
    if args.lean:
        check_lean(args.lean.resolve())


if __name__ == "__main__":
    main()
