"""Check the pinned gln readings throughout the course against local Git objects.

Read-only and optional. This checks addresses, hashes and text, not Lean
elaboration, proof terms, transitive axioms or the mathematical interpretation.
"""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from check_lessons import Curriculum, ROOT


PIN = "9924a353b78b2920c20fdf585ae0e302d6206451"
REPORT_COMMIT = "2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474"
MATHLIB = "d13f23b723b8a846827a245b89c10fc7d3f11612"
# Fingerprints of the unmodified files in https://math.mit.edu/~drew/gln/
HASHES = {
    "Challenge.lean": "7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d",
    "comparator.json": "ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e",
}
MODEL = "Results/Clauses/NumberFields/ReciprocityModels/"
# Anchor the reading to the actual declarations at the stated lines.
LANDMARKS = {
    "AbcConjecture/Preliminaries/WittJets/LocalFiltration.lean": {
        30: "def poleOrderFiltration", 50: "def locFil",
    },
    "AbcConjecture/Preliminaries/WittJets/WeightFiltration.lean": {
        36: "theorem WeightedDegreeLe.mono",
    },
    "AbcConjecture/Foundations/WittJets/ExactJets/Lifts/LevelFiltration.lean": {
        15: "theorem exists_window",
    },
    "ForMathlib/Combinatorics/IdentityTensorDecomposition.lean": {
        9: "structure CrossingDecomposition", 29: "def levelTerm", 33: "theorem sum_levelTerm",
    },
    "Challenge.lean": {
        8273: "def IsLocalLanglandsData", 8289: "def LLC",
        8796: "structure Fam", 8818: ".Cuspidal", 8833: "def Automorphic",
        8834: "Antitone x ∧ P.Quotient", 9400: "def HasFrobeniusEigenvalues",
        9401: "deg Φ = -1", 23577: "def Isobaric", 23711: "u + l / 2 = p",
        24287: "def GeometricRepresentations", 37661: "theorem galois_to_automorphic",
        37672: "theorem automorphic_to_galois",
    },
    "Results/Main.lean": {
        111: "theorem words", 174: "theorem galois_to_automorphic",
        190: "theorem automorphic_to_galois", 194: "modelsAdic.2",
    },
    MODEL + "AdicStatement.lean": {
        18: "def Matching", 19: "∀ᶠ v in cofinite", 26: "structure AdicReciprocity",
        27: "galois (", 28: "automorphic (", 29: "form_unique (",
        30: "representation_unique (", 31: "∃ T, ∀ g", 32: "cuspidal (", 33: "models (",
    },
    MODEL + "AdicDefs.lean": {
        10: "structure Geometric", 11: "continuous", 12: "ramified",
        14: "deRham", 16: "def Eigenvalues", 18: "ρ g⁻¹",
    },
}


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


def check(checkout):
    def git(*args):
        return subprocess.check_output(["git", "-C", str(checkout), *args])

    def source(name):
        data = git("cat-file", "blob", PIN + ":" + name)
        if name in HASHES:
            require(hashlib.sha256(data).hexdigest() == HASHES[name], f"Report hash differs for {name}")
        return data.decode("utf-8")

    require(git("rev-parse", PIN + "^").decode().strip() == REPORT_COMMIT, "Unexpected parent")
    changes = git("diff", "--no-ext-diff", "--name-status", REPORT_COMMIT, PIN, "--")
    require(changes.splitlines() == [b"A\tREADME.md"], "Check the changes from the report revision")
    require(source("lean-toolchain").strip() == "leanprover/lean4:v4.34.1", "Toolchain changed")
    packages = json.loads(source("lake-manifest.json"))["packages"]
    require([p["rev"] for p in packages if p["name"] == "mathlib"] == [MATHLIB], "Mathlib pin changed")
    config = json.loads(source("comparator.json"))
    require((config["challenge_module"], config["solution_module"]) == ("Challenge", "Results.All"),
            "Comparison modules changed")
    require(set(config["permitted_axioms"]) == {"propext", "Quot.sound", "Classical.choice"},
            "Configured axiom list changed")
    names = config["theorem_names"]
    targets = [s for s in names if s.startswith("Results.")]
    require(len(names) == len(set(names)) == 3858 and len(targets) == 29, "Target counts changed")
    require(names[9] == "Results.galois_to_automorphic" and names[11] == "Results.automorphic_to_galois",
            "Check the two index positions in lesson 481")

    files = {name: source(name) for name in LANDMARKS}
    for path, markers in LANDMARKS.items():
        lines = files[path].splitlines()
        for line, marker in markers.items():
            require(line <= len(lines) and marker in lines[line-1], f"Check {path}:{line}")

    # These particular challenge entries use ':= sorry'. Compare what is
    # written before that delimiter, ignoring differences in whitespace.
    challenge = files["Challenge.lean"]
    entry = source("Results/All.lean")
    solutions = []
    for module in ("Main", "Definitions", "Beyond"):
        require("import Results." + module in entry.splitlines(), f"Missing import of {module}")
        solutions.append(" ".join(source(f"Results/{module}.lean").split()))
    for qualified in targets:
        name = re.escape(qualified.removeprefix("Results."))
        declarations = re.findall(r"^theorem " + name + r"\b.*? :=(?= sorry)", challenge, re.M | re.S)
        require(len(declarations) == 1, f"Ambiguous target for {qualified}")
        signature = " ".join(declarations[0].split())
        require(sum(body.count(signature) for body in solutions) == 1, f"Check source text for {qualified}")

    # Earlier books also cite other revisions. Require every lesson on this pin.
    expected = {53, 98, 299, *range(481, 491), 500, 599, 600}
    files["Results/All.lean"] = entry
    files["comparator.json"] = source("comparator.json")
    prefix = "https://github.com/constantterm/gln/blob/" + PIN + "/"
    seen = set()
    checked = 0
    curriculum = Curriculum()
    curriculum.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    for number, name in enumerate(curriculum.lessons, 1):
        path = ROOT / name
        html = path.read_text(encoding="utf-8-sig")
        if number not in expected and prefix not in html:
            continue
        seen.add(number)
        pointers = re.findall(r'href="(https://github\.com/constantterm/gln/[^"]+)"', html)
        require(pointers, f"No source links in {path.name}")
        for link in pointers:
            file, _, fragment = link.removeprefix(prefix).partition("#")
            require(link.startswith(prefix) and file in files, f"Check pin or file in {path.name}: {link}")
            if fragment:
                lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
                require(lines and 1 <= int(lines[1]) <= int(lines[2] or lines[1]) <= len(files[file].splitlines()),
                        f"Out-of-range link in {path.name}: {fragment}")
            checked += 1
    require(seen == expected, f"Review source lessons {sorted(seen ^ expected)}")
    print(f"Read Git objects at {PIN} (independent of working-tree edits).")
    print(f"Report parent {REPORT_COMMIT}, README addition only, two report hashes agree.")
    print(f"{len(names)} names, {len(targets)} Results signatures agree as text, {checked} source links in {len(seen)} lessons.")
    print("Source checks only. No Lean build, axiom audit or proof verification was run.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", required=True, type=Path, help="Local gln Git checkout containing the pin")
    check(parser.parse_args().checkout)
