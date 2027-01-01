"""Read the pinned openai/math files used in TENSOR. No Lean code is run.

Choose an existing Git checkout, a directory with the original files at their
repository paths, or a read-only fetch from the pin. The ordinary course and
release checks remain independent of this optional research audit.
"""

import argparse
import hashlib
import json
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

from check_gln_sources import MATHLIB, PIN as GLN_PIN, require
from check_lessons import Curriculum, ROOT


MANIFEST = json.loads((ROOT / "openai-source-files.json").read_text(encoding="utf-8"))
FILES = MANIFEST["files"]
PIN = MANIFEST["revision"]
RAW = "https://raw.githubusercontent.com/openai/math/" + PIN + "/"
BLOB = "https://github.com/openai/math/blob/" + PIN + "/"
GLN = "https://github.com/constantterm/gln/blob/" + GLN_PIN + "/"
CURVE = "preprints/The-arithmetic-tensor-curve-December-30-2026/"
TARGETS = "lean/ComparatorChallenges/"
PACKET = {
    "openai-arithmetic-tensor-geometry-2026-12-11.pdf":
        "preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf",
    "openai-simultaneous-adelic-comparison-2026-12-14.pdf":
        "preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf",
}
RETROSPECTIVE = {
    33, 34, 35, 67, 68, 69, 79, 92, *range(94, 101), 105, *range(191, 201),
    299, 400, 448, 450, 453, *range(471, 491), 532, 537, *range(597, 601),
    652, 656, 658, 660, 700, 735, 768, 788, 789, 794, 797, 798, 799,
}


def git_file(directory, rev, path):
    return subprocess.check_output(["git", "-C", str(directory), "cat-file", "blob", rev + ":" + path])


def sources(directory):
    require(re.fullmatch("[0-9a-f]{40}", PIN), "Expected an exact Git revision")
    git = directory and (directory / ".git").exists()

    def get(path):
        require(re.fullmatch(r"[A-Za-z0-9_./-]+", path) and not path.startswith("/") and
                ".." not in path, f"Invalid source path {path}")
        if git:
            data = git_file(directory, PIN, path)
        elif directory:
            data = (directory / path).read_bytes()
        else:
            request = Request(RAW + path, headers={"User-Agent": "TENSOR-reading-check"})
            with urlopen(request, timeout=60) as response:
                data = response.read(24 * 1024 * 1024)
        require(hashlib.sha256(data).hexdigest() == FILES[path]["sha256"], f"Review the bytes of {path}")
        return path, data

    with ThreadPoolExecutor(max_workers=4) as pool:
        return dict(pool.map(get, FILES))


def header(source, name, span=None):
    match = re.search(r"^theorem " + re.escape(name) + r"\b.*?(?= :=\s*by\b)", source, re.M | re.S)
    require(match, f"Check the declaration of {name}")
    lines = tuple(source.count("\n", 0, pos) + 1 for pos in match.span())
    if span:
        require(lines == span, f"The scope page points away from {name}")
    return " ".join(match.group().split()), lines


def compare(data, guide):
    papers = data[CURVE + "guide/README.md"].decode()
    scope = data["lean/docs/389.md"].decode()
    registry = data["lean/formalization.yaml"].decode()
    ids = re.findall(r"^\| \[([IVX]+(?:\.[A-Z])?)\]\(\.\./", papers, re.M)
    require(len(ids) == len(set(ids)) == 39 and sum("." in x for x in ids) == 10,
            "Review the 29 numbered papers and 10 companions")
    cited = set(re.findall(re.escape(CURVE) + r"([^/]+)/paper\.pdf", scope))
    indexed = set(re.findall(r"id: \.\./" + re.escape(CURVE) + r"([^/]+)/paper\.pdf", registry))
    require(cited == indexed == set("I II III IV V VI VII VIII XI XII XIII".split()),
            "Review the distinct lists of paper IDs and comparator links")
    links = re.findall(r"ComparatorChallenges/(\w+)\.lean#L(\d+)-L(\d+)", scope)
    require(len(links) == len({file for file, _, _ in links}) == 11, "Review the family 389 target list")
    for file, a, b in links:
        config = TARGETS + file + ".json"
        settings = json.loads(data[config])
        full_name, = settings["theorem_names"]
        theorem = full_name.split(".")[-1]
        require(settings["permitted_axioms"] == ["propext", "Quot.sound", "Classical.choice"] and
                settings["enable_nanoda"] is True, f"Review settings in {config}")
        target, solution = ["lean/" + settings[k + "_module"].replace(".", "/") + ".lean"
                            for k in ("challenge", "solution")]
        require(target == TARGETS + file + ".lean" and solution != target, f"Check module paths for {file}")
        record = (f"comparator_config: {config[5:]}\n      declaration: {full_name}\n"
                  f"      file: {solution[5:]}")
        require(record in registry, f"Check register entry for {file}")
        expected, _ = header(data[target].decode(), theorem, (int(a), int(b)))
        supplied, (c, d) = header(data[solution].decode(), theorem)
        require(expected == supplied, f"Headers differ for {full_name}")
        for part in (config, f"{target}#L{a}-L{b}", f"{solution}#L{c}-L{d}"):
            require('href="' + BLOB + part + '"' in guide, f"Missing target, solution or settings for {file}")
    print(f"Family 389 has {len(ids)} paper entries and {len(cited)} paper IDs in the scope list.")
    print(f"Compared {len(links)} registered target and solution headers as whitespace-normalized text.")


def check_link(source, link, data):
    origin = next((url for url in (RAW, BLOB) if link.startswith(url)), None)
    require(origin, f"Unpinned reading in {source}: {link}")
    path, _, anchor = link.removeprefix(origin).partition("#")
    require(path in data, f"Missing source for {link}")
    if not anchor:
        return
    if path.endswith(".pdf"):
        page = re.fullmatch(r"page=(\d+)", anchor)
        valid = page and 1 <= int(page[1]) <= FILES[path]["pages"]
    elif path.endswith(".lean"):
        valid = line_range(data[path], anchor)
    else:
        valid = f'name="{anchor}"' in data[path].decode()
    require(valid, f"Check the link from {source} to {path}#{anchor}")


def line_range(blob, anchor):
    lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", anchor)
    return lines and 1 <= int(lines[1]) <= int(lines[2] or lines[1]) <= len(blob.splitlines())


def check_readings(data, guide):
    def readings(html):
        return re.findall(r'href="(https://(?:github\.com|raw\.githubusercontent\.com)/openai/math/[^"]+)"', html)

    curriculum = Curriculum()
    curriculum.feed((ROOT / "curriculum.html").read_text(encoding="utf-8"))
    numbered = re.findall(r'<a href="([a-z0-9-]+\.html)">(\d+)(?: · |</a>)', guide)
    require(numbered, "Missing lesson references in the guide")
    for file, label in numbered:
        require(curriculum.lessons[int(label)-1] == file, f"Check lesson number {label} for {file}")
    seen = set()
    count = 0
    for number, file in enumerate(curriculum.lessons, 1):
        html = (ROOT / file).read_text(encoding="utf-8")
        links = readings(html)
        if number in (1167, 1170, 1177, 1195, 1200):
            block = "L294-L319" if number == 1167 else "L321-L339"
            require(links == [BLOB + "lean/ComparatorChallenges/StrongArtin.lean#" + block],
                    f"Review the Strong Artin comparison in {file}")
        if 1201 <= number <= 1300:
            spans = {1247: ["L1101-L1117"], 1264: ["L922-L938", "L1101-L1117"],
                     1270: ["L922-L938", "L1101-L1117"]}
            target = BLOB + "lean/ComparatorChallenges/GaloisReciprocity.lean#"
            require(links == [target + span for span in spans.get(number, [])],
                    f"Review the Frobenius and local factor readings in {file}")
        if number in RETROSPECTIVE:
            require(links and html.count('class="source-case"') == 1, f"Missing comparison in {file}")
        if links:
            seen.add(number)
        for link in links:
            check_link(file, link, data)
            count += 1
    require({n for n in seen if n <= 800} == RETROSPECTIVE, "Review the retrospective lesson list")
    for link in readings(guide):
        check_link("openai-math.html", link, data)
    print(f"Checked {count} readings across {len(seen)} lessons and {len(readings(guide))} guide links.")


def versions(read):
    manifest = json.loads(read("lake-manifest.json"))
    library, = [p["rev"] for p in manifest["packages"] if p["name"] == "mathlib"]
    return read("lean-toolchain").decode().strip(), library


def check(directory, packet, gln):
    guide = (ROOT / "openai-math.html").read_text(encoding="utf-8")
    data = sources(directory)
    print(f"Read {len(data)} files at openai/math {PIN}. All SHA-256 fingerprints agree.")
    compare(data, guide)
    check_readings(data, guide)
    pins = versions(lambda name: data["lean/" + name])
    require(pins == ("leanprover/lean4:v4.34.1", MATHLIB), "Review the recorded toolchain")
    if packet:
        for name, path in PACKET.items():
            require((packet / name).read_bytes() == data[path], f"Packet mismatch for {name}")
        print("Both original packet PDFs match the pinned files byte for byte.")
    if gln:
        require(pins == versions(lambda name: git_file(gln, GLN_PIN, name)), "Toolchain or mathlib differs")
        links = re.findall(r'href="(https://github\.com/constantterm/gln/[^"]+)"', guide)
        require(links, "No gln comparison links in the source guide")
        for link in links:
            require(link.startswith(GLN), f"Check the gln revision in {link}")
            source, _, anchor = link.removeprefix(GLN).partition("#")
            require(line_range(git_file(gln, GLN_PIN, source), anchor), f"Check the gln link {link}")
        print(f"Lean and mathlib pins agree with gln {GLN_PIN}. Checked {len(links)} guide references.")
    print("Text and source checks only. No Lean build, comparator run, axiom audit or proof verification.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    location = parser.add_mutually_exclusive_group(required=True)
    location.add_argument("--source-dir", type=Path, help="openai/math Git checkout or a tree of original raw files")
    location.add_argument("--online", action="store_true", help="Read just the manifest files at the fixed revision")
    parser.add_argument("--packet", type=Path, help="Local directory containing the two course research PDFs")
    parser.add_argument("--gln-checkout", type=Path, help="Local gln Git checkout with the recorded objects")
    args = parser.parse_args()
    check(args.source_dir, args.packet, args.gln_checkout)
