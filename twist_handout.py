"""Build the printable transfer exercise and key for TENSOR workshop 500."""

from argparse import ArgumentParser
from pathlib import Path
from textwrap import dedent

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


OUTPUT = Path(__file__).resolve().parent / "output" / "pdf" / "defend-the-twist.pdf"
INK, GREEN, RUST = "#153b34", "#086553", "#963e1a"
MINT, SAND, RULE = "#e8f2eb", "#f9ecde", "#92a79d"
WIDTH, HEIGHT = letter
LEFT, RIGHT = 43, WIDTH - 43


def handout(fonts, output):
    for family, name in (("Body", "segoeui"), ("Bold", "segoeuib"), ("Title", "georgiab")):
        pdfmetrics.registerFont(TTFont(family, str(fonts / (name + ".ttf"))))
    output.parent.mkdir(parents=True, exist_ok=True)
    doc = Canvas(str(output), pagesize=letter, invariant=1)
    doc.setTitle("Defend the twist | TENSOR · Volume V")
    doc.setAuthor("TENSOR / RADIX")
    doc.setSubject("Quadratic twists and a local Euler factor at 61")

    def label(x, y, text, size=11.4, face="Body", color=INK, right=RIGHT):
        width = pdfmetrics.stringWidth(text, face, size)
        if x + width > right + 0.1:
            raise ValueError(f"Text extends beyond {right}: {text}")
        missing = set(map(ord, text)) - set(pdfmetrics.getFont(face).face.charWidths)
        if missing:
            raise ValueError(f"Missing glyphs in {face}: {list(map(chr, missing))}")
        doc.setFont(face, size)
        doc.setFillColor(HexColor(color))
        doc.drawString(x, HEIGHT-y, text)

    def block(x, y, text, right=RIGHT, size=11.4, gap=16):
        for line in dedent(text).strip().splitlines():
            label(x, y, line, size, right=right)
            y += gap
        return y

    def rule(y, start=LEFT, stop=RIGHT, color=RULE, weight=0.55):
        doc.setStrokeColor(HexColor(color))
        doc.setLineWidth(weight)
        doc.line(start, HEIGHT-y, stop, HEIGHT-y)

    def panel(x, y, w, h, color):
        doc.setFillColor(HexColor(color))
        doc.roundRect(x, HEIGHT-y-h, w, h, 5, fill=1, stroke=0)

    def frame(n, title, subtitle):
        rule(32, color=GREEN, weight=3)
        label(LEFT, 52, "TENSOR    /    V     +     WORKSHOP 500", 9.7, "Bold", GREEN)
        label(480, 52, "STUDENT SHEET" if n == 1 else "TEACHER KEY", 9.7, "Bold", RUST)
        label(LEFT, 88, title, 29, "Title")
        label(LEFT, 111, subtitle, 11.5)
        rule(748)
        label(LEFT, 767, "RADIX   /   TENSOR    ·    Quadratic reciprocity and modular forms", 9.3, "Bold", GREEN)
        label(532, 767, f"{n}   /   2", 9.3, "Bold", RUST)

    def section(y, n, heading, text, lines=0):
        label(LEFT, y, f"0{n}", 12, "Bold", RUST)
        label(69, y, heading, 14.2, "Title", right=517)
        label(534, y, "2 PTS", 9.5, "Bold", GREEN)
        end = block(69, y+21, text)
        for i in range(lines):
            rule(end+7+i*17, start=69)
        return end+max(0, lines-1)*17+7

    def tables(filled):
        cells = [(43, 105, "Sheet"), (150, 135, "Original value"),
                 (287, 130, "Sign at 61"), (419, 150, "Twisted value")]
        for x, w, title in cells:
            panel(x, 130, w, 25, INK)
            label(x+10, 147, title, 10.7, "Bold", "#ffffff", x+w)
            for j, source in enumerate(("Curve", "Form")):
                y = 157+j*28
                panel(x, y, w, 26, MINT if j == 0 else SAND)
                text = {43: source, 150: "−10", 287: "−1", 419: "+10"}[x]
                if x == 43 or filled:
                    label(x+10, y+18, text, 11.4, "Bold", GREEN if j == 0 else RUST, x+w)

    frame(1, "Defend the twist", "Work at the prime 61. Cover the other row until you have justified your own three entries.")
    tables(False)
    block(LEFT, 234, """
        The curve is y² = x³ − 21²x. The form starts at level 32 and uses the filters at 3 and 7.
        Write χ for the square test in the indicated field. Its values are +1, −1 and 0.
    """)
    tasks = [
        (282, "Curve sheet", """
          The original curve y² = x³ − x has 72 projective points. Use x = 21u on the new curve.
          Find the original trace, then test 21 by computing 21³⁰ modulo 61. Record the new
          trace and the new projective count. You may use 21² = 14 modulo 61.
        """, 3),
        (413, "Form sheet", """
          Write 61 = u² + 4v² with u, v positive and u odd. The original coefficient is twice u,
          with sign given by the parity of (u − 1)/2 + v. Multiply by the two square signs of
          61 modulo 3 and 7. Explain why the signed primes give the twist 21.
        """, 3),
        (544, "Exchange the sheets", """
          Compare the rows. Write the common denominator in T. Use the second power
          trace to predict the projective count over the field with 61² elements.
        """, 2),
        (646, "Defend the scope", """
          Give a level that works. Which primes are set aside? State the identity that makes
          the sign comparison work at every allowed prime. Name one stronger claim still open
          in this argument.
        """, 2),
    ]
    for i, (y, name, task, lines) in enumerate(tasks):
        bottom = section(y, i+1, name, task, lines)
        maximum = tasks[i+1][0]-21 if i+1 < len(tasks) else 743
        if bottom > maximum:
            raise ValueError(f"Insufficient room below {name} ({bottom} > {maximum})")
    doc.showPage()

    frame(2, "Two routes to the same sign", "Award one point for each of the two checks in a section. Ask for the argument before the number.")
    tables(True)
    section(245, 1, "The substitution changes the excess", """
        The old trace is 62 − 72 = −10. Substitution gives 21³(u³ − u). Multiplication by 21
        permutes the inputs, and the character of 21³ equals the character of 21.
        Successive powers at exponents 2, 4, 8 and 16 are 14, 13, 47 and 13 modulo 61.
        Modulo 61, (13 · 47)(13 · 14) = 1 · (−1). The trace is 10 and the count is 52.
    """)
    section(355, 2, "The filters change the coefficient", """
        The representation 61 = 5² + 4 · 3² gives parity exponent 2 + 3 = 5. Thus the two
        equal weights contribute −5 each. The original coefficient is −10.
        Modulo 3 the residue 1 is a square. Modulo 7 the residue 5 is outside 1, 2, 4.
        The filter sign is −1, giving 10. The signed primes are −3 and −7, with product 21.
    """)
    panel(LEFT, 451, RIGHT-LEFT, 96, MINT)
    label(56, 473, "03    /    Compare and predict", 13.6, "Title", GREEN)
    label(519, 473, "2 PTS", 9.5, "Bold", GREEN)
    block(56, 494, """
        Both denominators are 1 − 10T + 61T². The second power trace is 10² − 2 · 61 = −22.
        The count is 61² + 1 − (−22) = 3744. If a learner gets a trace of 39, ask which term
        in the reciprocal series they computed. Its quadratic coefficient is 10² − 61.
    """, right=555, size=11.1)
    section(580, 4, "A general statement has to explain the signs", """
        A valid level is 32 · 21² = 14112. The argument sets aside 2, 3 and 7. For every other
        prime p the square sign of 21 modulo p is the product of the signs of p modulo
        3 and 7, by signed quadratic reciprocity. Each translation filter preserves the
        good-prime Hecke equation with that sign. We also need the original prime match.
        This proves neither minimality of the level nor the factors at the excluded primes.
    """)
    rule(699)
    label(LEFT, 720, "Return to the argument", 10.7, "Bold", GREEN)
    label(LEFT, 737, "491 · Substitution     /     497 · Reciprocity     /     499 · Cusp condition     /     500 · Family", 10.2)
    doc.showPage()
    doc.save()


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fonts", type=Path, required=True, help="Directory with Georgia Bold and Segoe UI")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    handout(args.fonts, args.output)
    print(args.output)
