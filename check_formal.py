"""Compare the course excerpts, then optionally compile just TENSOR's small Lean proofs."""

import argparse
import os
import re
import subprocess
import tempfile
from html import unescape
from pathlib import Path

from check_lessons import Curriculum, ROOT


SOURCE = ROOT / "proofs" / "Seminar.lean"
NAMES = (
    "signedCount", "evenBlind", "recoverNegative", "repeatedProducts", "swapBlind",
    "exchangeFactors", "middleWitness", "scaleTest", "atSeventeen", "oralTest",
    "sharedGivesLocal", "noCommon", "omitOne", "discardMore", "sizes",
    "localAuxiliary", "orderCases", "unpack", "exportResult", "twoStageDefense",
)
PROPEXT = {"evenBlind", "exchangeFactors"}


def check_excerpts(source):
    course = Curriculum()
    course.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    if re.search(r"\b(?:admit|sorry|axiom|native_decide|sorryAx)\b", source):
        raise ValueError("Unexpected proof shortcut or axiom declaration in the seminar file")
    sections = re.split(r"^-- (10[78]\d|1090) · [^\n]+\n", source, flags=re.M)
    if sections[1::2] != list(map(str, range(1071, 1091))):
        raise ValueError("Expected twenty lesson sections in order")
    for n, (body, name) in enumerate(zip(sections[2::2], NAMES, strict=True), 1071):
        body = body.removesuffix("end TensorSeminar\n").strip()
        if re.findall(r"^theorem (\w+)", body, re.M) != [name]:
            raise ValueError(f"Check declaration in section {n}")
        html = (ROOT / course.lessons[n-1]).read_text(encoding="utf-8-sig")
        snippets = re.findall(r'<pre class="seminar-lean"><code>(.*?)</code></pre>', html, re.S)
        if (list(map(unescape, snippets)) != [body] or
                html.count('href="proofs/Seminar.lean" download') != 1):
            raise ValueError(f"Check Lean excerpt and download in lesson {n}")
    print("All 20 lesson excerpts match proofs/Seminar.lean and link to it.")


RECOVERY = ROOT / "proofs" / "Recovery.lean"
RECOVERY_SECTIONS = [10*u-k for u in range(111, 121) for k in (7, 4, 1)]
RECOVERY_NAMES = (
    "signed_input", "power_formula", "moved", "disagree",
    "move_add", "preserves_height", "lifts_exist", "no_section",
    "undo_left", "sum_perm", "left_reindex", "normalize_on", "cannot_undo_zero",
    "kernel_step", "carry_twice", "order_matters", "plane_norm", "plane_count",
    "act_identity", "act_product", "pair_equal", "isomorphic_of_counts",
    "triple_mod_two", "no_reduced_root", "moves_apart", "sign_product", "fixed_formula",
    "square_laws", "square_orbits", "count_after_rename", "cycle_coefficients", "top_sign",
    "inverse_move_check", "class_invariant", "class_recovery", "sample_equal",
    "missing_turn", "missed_by_sample", "binary_square", "binary_fixed",
    "binary_nontrivial", "extra_batch", "distinct_dimensions", "upper_blocks",
    "trace_layers", "count_from_cover", "cyclic_two", "every_trace", "no_identification",
)
RECOVERY_PROPEXT = {
    "power_formula", "move_add", "preserves_height", "no_section", "sum_perm",
    "left_reindex", "order_matters", "triple_mod_two", "no_reduced_root", "moves_apart",
    "fixed_formula", "count_after_rename", "inverse_move_check", "class_invariant",
    "extra_batch", "upper_blocks", "trace_layers", "count_from_cover", "cyclic_two", "every_trace",
}
RECOVERY_QUOT = {
    "no_section", "pair_equal", "isomorphic_of_counts", "no_reduced_root",
    "count_after_rename", "count_from_cover", "cyclic_two",
}


RECIPROCITY = ROOT / "proofs" / "Reciprocity.lean"
RECIPROCITY_PRACTICE = ROOT / "proofs" / "checks" / "ReciprocityPractice.lean"
RECIPROCITY_SECTIONS = [10*u-k for u in range(121, 131) for k in (7, 4, 1)]
RECIPROCITY_NAMES = (
    "depth_to_distance", "drop_middle", "middle_matters", "lift57", "reject_other",
    "product_at_three", "depth_one_impossible", "pair_roundtrip", "card_roundtrip",
    "generator_squares", "norm_routes", "doubled_check", "omega_square", "mixed_products",
    "recover_eleven", "index_square", "invisible_conjugate", "filter_product",
    "filter_identity_inverse", "stretch_count", "four_layers", "reflection_axis",
    "five_axis", "two_fails", "full_charge", "missed_half", "both_negative", "sign_fixed",
    "one_negative", "unit_expand", "visible_digit", "norm_expand", "norm_digit",
    "corrected_norm", "even_norm", "no_minus_five", "on_input", "unique_label",
    "inverse_coset", "inverse_law", "bad_row", "second_layer", "first_witness", "cutoff",
    "below_three", "budget_edge", "image_closed", "compress28", "fibers28", "ideal_total",
    "outside_labels", "inspect_places", "principal98", "denominator_matters",
    "compatible_ones", "twice_ones", "root_order", "norm_steps", "different_futures",
)
RECIPROCITY_PROPEXT = {
    "depth_to_distance", "drop_middle", "product_at_three", "depth_one_impossible",
    "pair_roundtrip", "card_roundtrip", "doubled_check", "index_square", "stretch_count",
    "five_axis", "both_negative", "sign_fixed", "unit_expand", "visible_digit",
    "norm_expand", "norm_digit", "even_norm", "no_minus_five", "inverse_coset",
    "inverse_law", "compress28", "fibers28", "outside_labels", "inspect_places",
    "compatible_ones", "twice_ones", "different_futures",
}
RECIPROCITY_CHOICE = {
    "pair_roundtrip", "card_roundtrip", "doubled_check", "index_square", "both_negative",
    "unit_expand", "norm_expand", "norm_digit", "inverse_law", "compress28", "fibers28",
    "inspect_places",
}
RECIPROCITY_QUOT = {
    "depth_to_distance", "drop_middle", "depth_one_impossible", "pair_roundtrip",
    "card_roundtrip", "doubled_check", "index_square", "five_axis", "both_negative",
    "sign_fixed", "unit_expand", "visible_digit", "norm_expand", "norm_digit", "even_norm",
    "no_minus_five", "unique_label", "inverse_coset", "inverse_law", "compress28",
    "fibers28", "outside_labels", "inspect_places", "twice_ones", "different_futures",
}
EXERCISE_PROPEXT = {
    "try1213", "try1243", "try1259", "try1263", "try1266", "try1269", "try1276", "try1279",
    "try1283", "try1286", "try1293", "try1299",
}
EXERCISE_CHOICE = {
    "try1266", "try1276", "try1279", "try1293",
}
EXERCISE_QUOT = {
    "try1213", "try1243", "try1259", "try1263", "try1266", "try1269", "try1276", "try1279",
    "try1283", "try1286", "try1293", "try1299",
}


def check_volume(source, module, namespace, expected_sections, names):
    course = Curriculum()
    course.feed((ROOT / "curriculum.html").read_text(encoding="utf-8-sig"))
    if re.search(r"\b(?:admit|sorry|axiom|unsafe|native_decide|sorryAx)\b", source):
        raise ValueError(f"Unexpected proof shortcut or axiom declaration in {module}.lean")
    sections = re.split(r"^-- (\d{4}) · [^\n]+\n", source, flags=re.M)
    if list(map(int, sections[1::2])) != expected_sections:
        raise ValueError(f"Check lesson numbers for the thirty {module} labs")
    if tuple(re.findall(r"^(?:theorem|lemma) (\w+)", source, re.M)) != names:
        raise ValueError(f"Review the theorem inventory for {module}.lean")
    excerpts = dict(zip(expected_sections, sections[2::2], strict=True))
    for n in range(expected_sections[0]-2, expected_sections[-1]+2):
        html = (ROOT / course.lessons[n-1]).read_text(encoding="utf-8-sig")
        snippets = re.findall(r'<pre class="seminar-lean"><code>(.*?)</code></pre>', html, re.S)
        expected = [excerpts[n].removesuffix(f"end {namespace}\n").strip()] if n in excerpts else []
        if (list(map(unescape, snippets)) != expected or
                html.count(f'href="proofs/{module}.lean" download') != len(expected)):
            raise ValueError(f"Check {module} excerpt and download in lesson {n}")
    print(f"All 30 lab excerpts and downloads match proofs/{module}.lean.")


PRACTICE = ROOT / "proofs" / "checks" / "RecoveryPractice.lean"
PRACTICE_PROPEXT = {
    1106, 1113, 1116, 1119, 1123, 1126, 1129, 1133, 1136, 1143, 1149,
    1153, 1156, 1159, 1166, 1173, 1179, 1183, 1193, 1196, 1199,
}
PRACTICE_QUOT = {1106, 1113, 1116, 1119, 1149, 1173}


def check_practice(source, module, expected_sections):
    """Keep the instructor's fresh examples separate from the student excerpts."""
    if (re.findall(r"^import (.+)$", source, re.M) != [module] or
            re.search(r"\b(?:admit|sorry|axiom|unsafe|native_decide|sorryAx)\b", source)):
        raise ValueError(f"Review imports and proof methods in {module}Practice.lean")
    sections = re.split(r"^-- (\d{4}) · [^\n]+\n", source, flags=re.M)
    if list(map(int, sections[1::2])) != expected_sections:
        raise ValueError("Missing, extra or out-of-order practice check")
    for n, text in zip(expected_sections, sections[2::2], strict=True):
        if re.findall(r"^(?:theorem|lemma) (\w+)", text, re.M) != [f"try{n}"]:
            raise ValueError(f"Review practice check for lesson {n}")
    print("One instructor check is present for each of the 30 fresh lab problems.")


def audit_module(run, test, source, namespace, names, propext, quot, *, choice=(), export=False):
    """Compile an isolated copy and compare dependency reports declaration by declaration."""
    commands = "".join(f"\n#print axioms {namespace}.{name}" for name in names)
    test.write_text(source + commands + "\n", encoding="utf-8")
    options = ["-o", test.with_suffix(".olean").name] if export else []
    result = run(*options, test.name, cwd=test.parent)
    if result.returncode or "warning:" in result.stdout or "error:" in result.stdout:
        raise ValueError(result.stdout)
    for name in names:
        deps = []
        if name in propext:
            deps.append("propext")
        if name in choice:
            deps.append("Classical.choice")
        if name in quot:
            deps.append("Quot.sound")
        report = ("depends on axioms: [" + ", ".join(deps) + "]" if deps
                  else "does not depend on any axioms")
        if f"'{namespace}.{name}' {report}" not in result.stdout.splitlines():
            raise ValueError(f"Review axiom report for {name}\n{result.stdout}")


def audit_recovery(run, folder, source, practice):
    audit_module(run, folder / "Recovery.lean", source, "TraceRecovery", RECOVERY_NAMES,
                 RECOVERY_PROPEXT, RECOVERY_QUOT, export=True)
    print("Lean checked 49 Recovery theorems and their individual axiom reports.")
    audit_module(run, folder / PRACTICE.name, practice, "RecoveryPractice",
                 [f"try{n}" for n in RECOVERY_SECTIONS], {f"try{n}" for n in PRACTICE_PROPEXT},
                 {f"try{n}" for n in PRACTICE_QUOT})
    print("Lean checked 30 instructor witnesses and their individual axiom reports.")
    reject_claims(run, folder, "Recovery", "TraceRecovery",
                  ("shear (-5, 2) = (-3, -5)", "readClass twoLines Move.r = readClass plane Move.r"))


def audit_reciprocity(run, folder, source, practice):
    audit_module(run, folder / RECIPROCITY.name, source, "LocalReciprocity", RECIPROCITY_NAMES,
                 RECIPROCITY_PROPEXT, RECIPROCITY_QUOT, choice=RECIPROCITY_CHOICE, export=True)
    audit_module(run, folder / RECIPROCITY_PRACTICE.name, practice, "ReciprocityPractice",
                 [f"try{n}" for n in RECIPROCITY_SECTIONS], EXERCISE_PROPEXT, EXERCISE_QUOT,
                 choice=EXERCISE_CHOICE)
    print("Lean checked 59 Reciprocity theorems, 30 instructor exercises and their axiom reports.")
    # One bad sign and a cube substituted for a product of conjugates.
    reject_claims(run, folder, "Reciprocity", "LocalReciprocity",
                  ("sign7 3 = 1", "triple163 41 = 59"))


def reject_claims(run, folder, module, namespace, claims):
    control = folder / "FalseConclusion.lean"
    for claim in claims:
        control.write_text(f"import {module}\nopen {namespace}\n"
                           f"example : {claim} := by decide +kernel\n", encoding="utf-8")
        failure = run(control.name, cwd=folder)
        if (failure.returncode != 1 or failure.stdout.count("error:") != 1 or
                claim not in failure.stdout or "is false" not in failure.stdout):
            raise ValueError(f"Failed rejection test for {claim}\n{failure.stdout}")
        print(f"Lean rejected {claim}.")


def audit(lean, source, recovery, practice, reciprocity, exercises):
    if Path(lean).is_file():
        lean = str(Path(lean).absolute())

    def run(*args, cwd=None):
        env = dict(os.environ, LEAN_PATH=str(cwd)) if cwd else None
        return subprocess.run([lean, *args], cwd=cwd, env=env, text=True, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=360)

    version = run("--version")
    if version.returncode or "version 4.34.1," not in version.stdout:
        raise ValueError(f"Expected Lean 4.34.1, received {version.stdout.strip()}")
    print(version.stdout.strip())
    with tempfile.TemporaryDirectory() as scratch:
        test = Path(scratch) / "SeminarAudit.lean"
        audit_module(run, test, source, "TensorSeminar", NAMES, PROPEXT, set())
        print("Lean checked 20 proofs. Only evenBlind and exchangeFactors use propext.")
        negative = source + """
set_option maxRecDepth 4096 in
example : TensorSeminar.observed 13 11 = -6 := by decide +kernel
"""
        test.write_text(negative, encoding="utf-8")
        failure = run(str(test))
        if (failure.returncode != 1 or failure.stdout.count("error:") != 1 or
                "TensorSeminar.observed 13 11 = -6" not in failure.stdout or
                "is false" not in failure.stdout):
            raise ValueError(f"Wrong-sign control failed unexpectedly\n{failure.stdout}")
        audit_recovery(run, Path(scratch), recovery, practice)
        audit_reciprocity(run, Path(scratch), reciprocity, exercises)
    print("Lean rejected the false observation −6 at p = 13, d = 11.")
    print("Audit covers the student proofs and instructor exercises. Neither research development was compiled.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", help="Path to the Lean 4.34.1 executable")
    args = parser.parse_args()
    content = SOURCE.read_text(encoding="utf-8-sig")
    check_excerpts(content)
    recovery = RECOVERY.read_text(encoding="utf-8-sig")
    check_volume(recovery, "Recovery", "TraceRecovery", RECOVERY_SECTIONS, RECOVERY_NAMES)
    practice = PRACTICE.read_text(encoding="utf-8-sig")
    check_practice(practice, "Recovery", RECOVERY_SECTIONS)
    reciprocity = RECIPROCITY.read_text(encoding="utf-8-sig")
    exercises = RECIPROCITY_PRACTICE.read_text(encoding="utf-8-sig")
    check_volume(reciprocity, "Reciprocity", "LocalReciprocity", RECIPROCITY_SECTIONS, RECIPROCITY_NAMES)
    check_practice(exercises, "Reciprocity", RECIPROCITY_SECTIONS)
    if args.lean:
        audit(args.lean, content, recovery, practice, reciprocity, exercises)
    else:
        print("Source comparison only. For compilation and axiom reports, pass --lean PATH.")
