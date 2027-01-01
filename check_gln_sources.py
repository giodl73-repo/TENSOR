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
WEIL = "Functoriality/SmallRank/EtaleCohomology/WeilCohomology/"
SPECTRA = "GaussianModel/Ramanujan/Statement.lean"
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
    WEIL + "AdicCohomology.lean": {
        301: "def Zn", 305: "def Zn.r", 315: "abbrev TorsionEtaleCohomology",
        319: "red X h i (x n) = x m", 324: "def IntegralAdicCohomology.map",
        325: "if h : ∀ n m", 329: "else 0", 331: "abbrev RationalAdicCohomology",
        332: "def W", 335: "tr c i",
    },
    WEIL + "Product.lean": {
        114: "theorem red_mul", 115: ":= by", 116: "chg_symm_reduction_comp, cmp_red",
    },
    SPECTRA: {
        10: "def unipotent", 21: "def IsCuspidal", 25: "structure IsCuspForm",
        26: "ne_zero : φ ≠ 0", 28: "bounded", 30: "cuspidal", 32: "def HasCentralCharacter",
        38: "def adeleAt", 44: "def matrixAt", 45: "1 + (h - 1).map (adeleAt v)",
        48: "g * h - 1 =", 53: "def maximalCompact", 56: "def IsUnramified",
        58: "def heckeMatrix", 59: "if i < j then ϖ else 1", 61: "structure HasSatake",
        62: "unramified : IsUnramified", 63: "∀ j, 1 ≤ j → j ≤ n → ∀ g",
        64: "MulAction.orbit", 65: "Finset.univ.powersetCard j",
        67: "def RamanujanBeyondDegreeOne", 69: "¬v.asIdeal.absNorm.Prime",
        71: "def Ramanujan", 73: "HasSatake v φ α → ∀ i, ‖α i‖ = 1",
    },
    "Challenge.lean": {
        3928: "def blockScalarDiagonal", 3929: "if a.val < i then t else 1",
        3947: "structure IsCuspForm", 3950: "cen :", 3953: "IsAddFundamentalDomain",
        3961: "def q", 3975: "def hecke", 3978: "def Sat", 3979: "∀ i ≤ n, ∀ g",
        4038: "structure Form", 4079: "∀ v ∉ S, Sat v f.φ (a v)", 4083: "def ten",
        7799: "def unipotent", 7814: "structure IsCuspForm", 7824: "def adeleAt",
        7830: "def matrixAt", 7834: "g * h - 1 =", 7847: "structure HasSatake",
        7851: "Finset.univ.powersetCard j", 7868: "abbrev Sys", 7873: "∃ f, Par f S a",
        7881: "def tw", 7885: "def res",
        7488: "abbrev TorsionEtaleCohomology", 7494: "red X h i (x n) = x m",
        7502: "if h : ∀ n m", 7506: "else 0", 7510: "abbrev RationalAdicCohomology",
        7515: "tr c i", 7581: "theorem red_mul", 7582: ":= sorry",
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
    # The geometric examples refer to definitions and to a target outside Results.
    problem = challenge.splitlines()
    adic = files[WEIL + "AdicCohomology.lean"].splitlines()
    require([line for line in problem[7487:7515] if line.strip()] == adic[314:335],
            "Adic definition blocks differ after removing blank lines")
    implementation = files[WEIL + "Product.lean"].splitlines()
    stated = " ".join(problem[7580:7582]).partition(":=")[0]
    written = " ".join(implementation[113:115]).partition(":=")[0]
    require(stated == written and names[1386] == "EtaleCohomologyTheory.red_mul",
            "Check the reduction/product signature or target index in lesson 655")
    # Only the indicated fields are shared. Separate predicates elsewhere in
    # these files have different hypotheses and quantifier conventions.
    statement = files[SPECTRA].splitlines()
    for start, stop, target in ((10, 30, 7799), (38, 65, 7824)):
        require(statement[start-1:stop] == problem[target-1:target+stop-start],
                f"Rank and orbit definitions differ from the pinned source at {start}")
    require("a.esymm i" in problem[3978] and "1 ≤ j" in statement[62],
            "Review the zero-degree distinction in 789")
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
    expected = {
        53, 98, 299, *range(481, 491), 500, 599, 600, 652, 653, 654, 655, 660,
        *range(781, 791), 792, 793, 794, 795, 799, *range(951, 961),
        988, 989, 990, 999, 1000,
        1009, 1074, 1075, 1076, 1077, 1080, 1083, 1084, 1089,
        1195, 1200, 1247, 1261, 1264, 1267, 1285, 1287, 1290,
    }
    local_readings = {
        1247: ["L8104-L8115"], 1261: ["L8122-L8126"],
        1264: ["L1018-L1019", "L1329-L1337"], 1267: ["L8273-L8292"],
        1285: ["L1421-L1428", "L2318-L2323"], 1287: ["L1421-L1428"], 1290: ["L2318-L2323"],
    }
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
        if number in (1195, 1200):
            require(pointers == [prefix + "Challenge.lean#L9400-L9401"],
                    f"Review the Frobenius convention in {path.name}")
        if number in local_readings:
            require(pointers == [prefix + "Challenge.lean#" + span for span in local_readings[number]],
                    f"Review the reciprocity reading in {path.name}")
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
    print("Adic definitions agree, red_mul signature agrees and the comparator names it at index 1386.")
    print("Cusp and indexed Satake blocks agree. Checked the separate multiset and degree conventions.")
    print("Source checks only. No Lean build, axiom audit or proof verification was run.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkout", required=True, type=Path, help="Local gln Git checkout containing the pin")
    check(parser.parse_args().checkout)
