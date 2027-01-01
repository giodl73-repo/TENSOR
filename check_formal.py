"""Compare the course excerpts, then optionally compile just TENSOR's small Lean proofs."""

import argparse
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


def audit(lean, source):
    def run(*args):
        return subprocess.run([lean, *args], text=True, encoding="utf-8",
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=360)

    version = run("--version")
    if version.returncode or "version 4.34.1," not in version.stdout:
        raise ValueError(f"Expected Lean 4.34.1, received {version.stdout.strip()}")
    print(version.stdout.strip())
    with tempfile.TemporaryDirectory() as scratch:
        test = Path(scratch) / "SeminarAudit.lean"
        commands = "".join(f"\n#print axioms TensorSeminar.{name}" for name in NAMES)
        test.write_text(source + commands + "\n", encoding="utf-8")
        result = run(str(test))
        if result.returncode or "warning:" in result.stdout or "error:" in result.stdout:
            raise ValueError(result.stdout)
        for name in NAMES:
            dep = ("depends on axioms: [propext]" if name in PROPEXT
                   else "does not depend on any axioms")
            if f"'TensorSeminar.{name}' {dep}" not in result.stdout.splitlines():
                raise ValueError(f"Review axiom report for {name}\n{result.stdout}")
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
    print("Lean rejected the false observation −6 at p = 13, d = 11.")
    print("This audit covers the course file only. Neither research development was compiled.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", help="Path to the Lean 4.34.1 executable")
    args = parser.parse_args()
    content = SOURCE.read_text(encoding="utf-8-sig")
    check_excerpts(content)
    if args.lean:
        audit(args.lean, content)
    else:
        print("Source comparison only. For compilation and axiom reports, pass --lean PATH.")
