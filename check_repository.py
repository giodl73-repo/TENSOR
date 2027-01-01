"""Run TENSOR's offline checks from any working directory using Python 3.12+."""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

from check_lessons import LESSONS, ROOT
from check_study import Page
from skillpaks import PLAN


def check_links():
    """Verify local documentation and oral seminar links outside the published course."""
    site = "https://giodl73-repo.github.io/TENSOR/"
    paths = sorted(ROOT.glob("*.md"))
    for folder in ["docs", "context", ".roles", ".claude/skills", ".signals"]:
        paths.extend((ROOT / folder).rglob("*.md"))
    seminar = ROOT / "docs/proposals/grand-unified-seminar.html"
    anchors = {}
    problems = []
    checked = 0
    for path in [*paths, seminar, ROOT / "index.html"]:
        if path == ROOT / "index.html":
            links = [link for link in Page(path).links if link.startswith(site)]
        elif path == seminar:
            links = Page(path).links
        else:
            links = re.findall(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8-sig"))
        for link in links:
            url = urlsplit(link)
            if link.startswith(site):
                url = urlsplit(link.removeprefix(site) or "index.html")
                base = ROOT
                if url.path in {f"TENSOR-{LESSONS}.zip", f"TENSOR-{LESSONS}.zip.sha256",
                                "TENSOR-1000.zip", "TENSOR-1000.zip.sha256",
                                "TENSOR-1100.zip", "TENSOR-1100.zip.sha256",
                                "TENSOR-1200.zip", "TENSOR-1200.zip.sha256"}:
                    continue  # Generated after the link checks.
            elif url.scheme or url.netloc:
                continue
            else:
                base = path.parent
            target = (base / unquote(url.path)).resolve() if url.path else path
            checked += 1
            if not target.is_relative_to(ROOT) or not target.exists():
                problems.append(f"{path.relative_to(ROOT)} points outside the project or to a missing file: {link}")
            elif url.fragment and target in (ROOT / "skillpaks", ROOT / "skillpaks/index.html"):
                # The game reads the level from location.hash before rendering its pins.
                if url.fragment not in {f"level-{n}" for n in range(1, len(PLAN) + 1)}:
                    problems.append(f"{path.relative_to(ROOT)} points to an unknown level: {link}")
            elif url.fragment and target.suffix in (".html", ".md"):
                if target not in anchors:
                    if target.suffix == ".html":
                        anchors[target] = set(Page(target).ids)
                    else:
                        headings = re.findall(r"^#+\s+(.+)$", target.read_text(encoding="utf-8-sig"), re.M)
                        anchors[target] = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                           for h in headings}
                if unquote(url.fragment) not in anchors[target]:
                    problems.append(f"{path.relative_to(ROOT)} has no destination for {link}")
    if problems:
        raise ValueError("\n".join(problems))
    print(f"{checked} local links in project documentation and the seminar checked.")


def example(args, expected_code, expected_output):
    result = subprocess.run([sys.executable, "-X", "utf8", "count_points.py", *args],
                            cwd=ROOT, capture_output=True, encoding="utf-8")
    if result.returncode != expected_code or expected_output not in result.stdout + result.stderr:
        raise RuntimeError(f"Unexpected result for {args}: {result.returncode} {result.stdout} {result.stderr}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", action="store_true", help="Also build and read back the offline ZIP")
    parser.add_argument("--site", type=Path, help="Build the ZIP and stage the site in a new directory")
    args = parser.parse_args()
    for bad in ["2", "9"]:
        example([bad], 2, "expected an odd prime")
    example(["5", "7"], 0, "p=5: points=8, a_p=-2\np=7: points=8, a_p=0")
    print("Two invalid inputs rejected. Recovered with the counts at 5 and 7.")
    check_links()
    # package_course runs the same three core checks before writing an archive.
    scripts = ["check_twists", "check_geometry", "check_spectra", "check_convolution",
               "check_research", "check_seminar", "check_formal"]
    if not args.site:  # A site build checks the pilot during staging.
        scripts.append("skillpaks")
    scripts.extend(["package_course"] if args.package or args.site else ["check_lessons", "check_study", "verify_examples"])
    for script in scripts:
        print(f"Running {script}.py", flush=True)
        command = [sys.executable, "-X", "utf8", str(ROOT / (script + ".py"))]
        if args.site and script == "package_course":
            command.extend(["--site", str(args.site.resolve())])
        subprocess.run(command, cwd=ROOT, check=True)
    print("All offline checks passed.")


if __name__ == "__main__":
    main()
