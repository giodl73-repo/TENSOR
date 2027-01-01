"""Build the standalone browser course for local reading, without the Folio library."""

import argparse
import io
from pathlib import Path
import subprocess
import sys
from hashlib import sha256
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from check_lessons import LESSONS, ROOT
from check_study import Page
from skillpaks import stage_pilot


START = """TENSOR · 1300 lessons in thirteen volumes
TENSOR, by Gio Della-Libera · https://github.com/giodl73-repo/TENSOR
Originally developed in RADIX · https://github.com/giodl73-repo/RADIX
See LICENSE.md for content, software and attribution terms.

Extract this whole folder before opening index.html in your browser.
Keep the concepts folder and the style and script files beside the lessons.

Where to begin
  index.html             course home, books, study paths and concept search
  openai-math.html       compare research claims, calculations and formal statements
  langlands-path.html  32 lessons from the count at five to a family of twisted matches
  local-global-path.html  32 lessons from bad reduction to a central value
  geometry-path.html  32 lessons from the missing chart to a family trace
  spectra-path.html  32 lessons from the Hecke action to a symmetric-square lift
  convolution-path.html  32 lessons from a lattice fiber to a three-leg comparison
  research-path.html  32 lessons from eight points to a degree-four transfer
  synthesis-path.html 48 lessons from a lost sign to a four-curve defense
  recovery-path.html  48 lessons from one hidden movement to a reconstruction theorem
  reciprocity-path.html  48 lessons from lifting roots to global reciprocity
  tensor-path.html     28 lessons from a price table to a tensor bound
  proof-path.html      16 lessons from seven columns to a proof for infinitely many primes
  output/pdf/two-ways-to-get-zero.pdf    Student sheet and teacher key at 47
  output/pdf/defend-the-twist.pdf        Student sheet and teacher key at 61
  output/pdf/defend-the-center.pdf       Cumulative exam and separate teacher key
  output/pdf/defend-the-family.pdf       Cumulative exam and separate teacher key
  output/pdf/defend-the-spectrum.pdf       Cumulative exam and separate teacher key
  output/pdf/defend-the-three-legs.pdf       Cumulative exam and separate teacher key
  output/pdf/defend-the-quartic.pdf       Cumulative exam and separate teacher key
  output/pdf/defend-the-probes.pdf       Volume XI written defense and separate teacher key
  output/pdf/defend-the-reconstruction.pdf  Volume XII exam and teacher key
  proofs/Recovery.lean The 30 labs for lessons 1101 to 1200
  output/pdf/defend-the-splitting-rule.pdf  Volume XIII exam and teacher key
  proofs/Reciprocity.lean The 30 labs for lessons 1201 to 1300
  proofs/Seminar.lean  The 20 course proofs in lessons 1071 to 1090
  instructor.html      ten placement questions, worked answers and teaching plans
  curriculum.html      search every lesson by number, topic or title
  problem-book.html    Volume II, worked problems and workshops
  tensor-methods.html  Volume III, tensor methods and related subjects
  proof-book.html      Volume IV, proofs in algebra, analysis and geometry
  correspondence-book.html   Volume V, local factors, reciprocity and twisted forms
  local-global-book.html     Volume VI, bad primes, conductors and central values
  geometry-book.html     Volume VII, curves, sheaves, counts and families
  spectra-book.html     Volume VIII, lattices, Hecke operators and the symmetric square
  convolution-book.html     Volume IX, tensors and geometry
  research-book.html     Volume X, point counts, two modular forms and a global transfer
  synthesis-book.html    Volume XI, The Grand Unified Seminar
  recovery-book.html     Volume XII, What traces determine
  reciprocity-book.html  Volume XIII, Local fields and reciprocity

The Lean excerpts are readable without installing software. To replay the course
proofs with Lean 4.34.1 installed, run these commands from this folder.

  lean proofs/Seminar.lean
  lean proofs/Recovery.lean
  lean proofs/Reciprocity.lean

The examples run locally. Links to books, papers and repositories need internet
access. Browser storage for files opened from disk varies. For shared progress
across guides, serve this extracted folder from one local address. If Python is
installed, run the following from this folder and use http://127.0.0.1:8858/

  python -m http.server 8858 --bind 127.0.0.1

Folio keeps its own route progress. This copy contains no personal checkmarks.
"""


def course_files():
    """Follow local resources from the home page and exclude unrelated files."""
    pending = [ROOT / "index.html"]
    files = {}
    while pending:
        path = pending.pop()
        key = path.relative_to(ROOT).as_posix()
        if key in files:
            continue
        if path.suffix not in {".html", ".css", ".js"} and key not in {
                "LICENSE.md", "output/pdf/two-ways-to-get-zero.pdf", "output/pdf/defend-the-twist.pdf",
                "output/pdf/defend-the-center.pdf",
                "output/pdf/defend-the-family.pdf",
                "output/pdf/defend-the-spectrum.pdf",
                "output/pdf/defend-the-three-legs.pdf",
                "output/pdf/defend-the-quartic.pdf",
                "output/pdf/defend-the-probes.pdf",
                "output/pdf/defend-the-reconstruction.pdf",
                "output/pdf/defend-the-splitting-rule.pdf",
                "proofs/Seminar.lean", "proofs/Recovery.lean", "proofs/Reciprocity.lean"}:
            raise ValueError(f"Review the linked file before packaging it: {key}")
        files[key] = path.read_bytes()
        if path.suffix == ".html":
            for link in Page(path).links:
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                pending.append((path.parent / unquote(url.path)).resolve())
    expected = {p.relative_to(ROOT).as_posix() for glob in ("*.html", "concepts/*.html")
                for p in ROOT.glob(glob)}
    missing = expected - files.keys()
    if missing:
        raise ValueError(f"Pages unreachable from the home page: {sorted(missing)}")
    files["START-HERE.txt"] = START.encode("utf-8")
    if "LICENSE.md" not in files:
        raise ValueError("Link the TENSOR license from the course home before packaging")
    return files


def archive_bytes(name, data):
    """Match the lesson fingerprint convention across Git checkout line endings."""
    if name.endswith((".html", ".css", ".js", ".md", ".txt", ".lean")):
        return data.replace(b"\r\n", b"\n")
    return data


def stage_site(directory, files, archive, data):
    """Publish the checked course and download alongside the optional teaching pilots."""
    directory.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    guide = "docs/proposals/grand-unified-seminar.html"
    (directory / guide).parent.mkdir(parents=True)
    (directory / guide).write_bytes(archive_bytes(guide, (ROOT / guide).read_bytes()))
    # Only the served edition has a sibling archive. Resolve it on the same host
    # for local previews and Pages, without a stale download inside the ZIP.
    home = directory / "index.html"
    text = home.read_text(encoding="utf-8")
    anchor = '<a href="reciprocity-book.html">Volume XIII · Local fields and reciprocity</a>'
    if text.count(anchor) != 1:
        raise ValueError("Review the download position on the course home")
    download = f'<a href="{archive}" download>Download the offline course (ZIP)</a>'
    home.write_text(text.replace(anchor, download + " · " + anchor), encoding="utf-8", newline="\n")
    stage_pilot(directory)
    (directory / archive).write_bytes(data)
    (directory / (archive + ".sha256")).write_text(
        f"{sha256(data).hexdigest()}  {archive}\n", encoding="ascii", newline="\n")
    print(f"Staged {len(files)} course files, seminar, download and checksum in {directory}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, help="Also stage the browser edition in a new directory")
    args = parser.parse_args()
    if args.site and args.site.exists():
        parser.error("--site requires a new directory")
    for script in ("check_lessons.py", "check_study.py", "verify_examples.py"):
        subprocess.run([sys.executable, "-X", "utf8", str(ROOT / script)], check=True)
    files = {name: archive_bytes(name, data) for name, data in course_files().items()}
    stream = io.BytesIO()
    with ZipFile(stream, "w") as archive:
        for name in sorted(files):
            member = ZipInfo("TENSOR/" + name, date_time=(1980, 1, 1, 0, 0, 0))
            member.create_system = 3
            member.external_attr = 0o100644 << 16
            archive.writestr(member, files[name], compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(stream) as check:
        for name, content in files.items():
            if check.read("TENSOR/" + name) != content:
                raise ValueError(f"Archive does not match the source: {name}")
    data = stream.getvalue()
    target = ROOT / f"TENSOR-{LESSONS}.zip"
    target.write_bytes(data)
    if args.site:
        stage_site(args.site, files, target.name, data)
    print(f"{target.name} · {len(files)} files · {len(data)} bytes · SHA-256 {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
