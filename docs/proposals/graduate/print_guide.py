"""Print the planning guide, reading cards and pencil-and-paper stripe record."""
from argparse import ArgumentParser
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from plan import HANDOFFS, MIX, ROOT, belt_for, bounds, read_plan, require, validate


W, H = letter
A, Z, D = 40, W - 40, W - 80
INK, FOREST, MUTED = "#182f2b", "#103932", "#465f59"
PALE, BORDER, PARCHMENT = "#eaf1eb", "#c8d5cc", "#faf8f0"
GOLD, WHITE = "#f7dc9b", "#ffffff"
LICENSE = "https://creativecommons.org/licenses/by-nc/4.0/"
OUTPUT = ROOT / "output/pdf/graduate-roadmap.pdf"
FONTS = dict(Body="segoeui", Bold="segoeuib", Title="georgia", Italic="georgiai")


def clean(s):
    return str(s).replace("–", "-").replace("—", "-")


def width(s, face, size):
    return pdfmetrics.stringWidth(clean(s), face, size)


class Guide:
    def __init__(self, fonts, path):
        for face, name in FONTS.items():
            pdfmetrics.registerFont(TTFont(face, str(fonts / (name + ".ttf"))))
        path.parent.mkdir(parents=True, exist_ok=True)
        self.c = Canvas(str(path), pagesize=letter, invariant=True, lang="en-US", pageCompression=True)
        self.c.setTitle("The road to 2,000 | TENSOR SkillPaks")
        self.c.setAuthor("Gio Della-Libera / TENSOR")
        self.c.setSubject("Graduate proposal · Volumes XII-XX · Levels 25-60")
        self.p = 0

    def block(self, x, y, w, h, color, radius=0):
        self.c.setFillColor(HexColor(color))
        self.c.roundRect(x, H-y-h, w, h, radius, fill=1, stroke=0)

    def rule(self, x, y, end, color=BORDER, weight=.6):
        self.c.setStrokeColor(HexColor(color))
        self.c.setLineWidth(weight)
        self.c.line(x, H-y, end, H-y)

    def text(self, x, y, s, size=10.3, face="Body", color=INK, *, right=Z, align="left", fit=0, link=None):
        s = clean(s)
        missing = set(map(ord, s)) - set(pdfmetrics.getFont(face).face.charWidths)
        require(not missing, f"Missing glyph in {face} for {s}")
        while fit and size > fit and width(s, face, size) > right-x:
            size = round(size-.1, 2)
        length = width(s, face, size)
        require(length <= right-x+.25, f"Page {self.p}, line too wide by {length-(right-x):.1f} at {y}: {s}")
        if align == "right":
            x = right-length
        if align == "center":
            x += (right-x-length)/2
        self.c.setFillColor(HexColor(color))
        self.c.setFont(face, size)
        self.c.drawString(x, H-y, s)
        if link:
            rect = (x, H-y-3, x+length, H-y+size)
            self.rule(x, y+1.8, x+length, color, .45)
            if link.startswith("#"):
                self.c.linkAbsolute(s, link[1:], Rect=rect, thickness=0)
            else:
                self.c.linkURL(link, rect, relative=0, thickness=0)
        return x+length

    def para(self, x, y, right, s, size=10.3, leading=13.8, lines=2, color=INK, face="Body"):
        rows = [""]
        for word in clean(s).split():
            candidate = (rows[-1] + " " + word).strip()
            if width(candidate, face, size) <= right-x:
                rows[-1] = candidate
            else:
                rows.append(word)
        require(len(rows) <= lines, f"Page {self.p}, {len(rows)} lines at {y} for {s}")
        for j, row in enumerate(rows):
            self.text(x, y+j*leading, row, size, face, color, right=right)
        return y+leading*len(rows)

    def start(self, key, title, left, right):
        if self.p:
            self.c.showPage()
        self.p += 1
        self.c.bookmarkPage(key)
        self.c.addOutlineEntry(clean(title), key)
        self.text(A, 31, "T E N S O R", 10, "Bold", FOREST, link="#start" if self.p > 1 else None)
        self.text(A+75, 31, " /    " + left, 9.2, "Bold", MUTED)
        self.text(A+271, 31, right, 9.2, "Bold", FOREST, align="right")
        self.rule(A, 42, Z, FOREST, 1)
        self.rule(A, 749, Z)
        x = self.text(A, 766, "© 2027 Gio Della-Libera   ·   ", 8.7, "Body", MUTED)
        self.text(x, 766, "CC BY-NC 4.0", 8.7, "Body", MUTED, link=LICENSE)
        self.text(A+216, 766, "GRADUATE PROPOSAL", 8.1, "Bold", MUTED)
        self.text(Z-146, 766, f"SKILLPAKS     /     {self.p:02d} of 12", 8.5, "Bold", FOREST, align="right")

    def stripes(self, right, top, count, earned, color, empty):
        for i in range(count):
            x = right - (count-i)*8
            path = self.c.beginPath()
            path.moveTo(x, H-top-16)
            path.lineTo(x+4.5, H-top-16)
            path.lineTo(x+7, H-top)
            path.lineTo(x+2.5, H-top)
            path.close()
            self.c.setFillColor(HexColor(color if i < earned else empty))
            self.c.drawPath(path, fill=1, stroke=0)

    def cover(self, plan):
        self.start("start", "The road to 2,000", "SKILLPAKS", "LEVELS 25-60    /    VOLUMES XII-XX")
        self.block(A, 57, D, 108, FOREST, 11)
        x = self.text(A+19, 103, "The road to ", 36, "Title", WHITE)
        self.text(x, 103, "2,000", 36, "Italic", GOLD)
        self.text(A+20, 127, "When do two descriptions determine the same object?", 12.4, "Bold", WHITE)
        self.text(A+20, 146, "Nine volumes   /   900 proposed lessons   /   108 SkillPaks   /   36 new stripes", 11, "Body", GOLD)
        self.para(A, 188, Z, "The live course ends at lesson 1100 and Black IV. Keep your Black Belt. Each new level adds one stripe when you defend a fresh case. A color can carry across a volume boundary.", 10.9, 14.8)
        self.text(A, 230, "CHOOSE A BELT", 9, "Bold", MUTED)
        self.text(A+277, 230, "Select a belt to open its first volume", 9.2, "Body", MUTED, align="right")
        for i, (b, span) in enumerate(zip(plan["belts"], HANDOFFS)):
            y = 241 + i*68
            n = b["last"]-b["first"]+1
            book = (span[0]-1)//100 + 1
            self.block(A, y, 116, 58, b["ink"], 6)
            self.text(A+10, y+19, b["color"], 12, "Bold", WHITE, link=f"#book{book}")
            self.stripes(A+104, y+30, n, n, "#fff9e8", PALE)
            self.text(A+10, y+44, f"{n}", 13, "Bold", WHITE)
            self.text(A+129, y+13, f'L{b["first"]}-{b["last"]}    /    {span[0]}-{span[1]}    /    {b["region"]}', 10, "Bold", b["ink"])
            self.para(A+129, y+31, Z, b["question"], 11.8, 13.2, 1, INK, "Title")
            self.text(A+129, y+48, [
                "Representations, trace reconstruction and the limits of character data",
                "Local fields, reciprocity, bad reduction and gluing curves",
                "Cohomology, Galois representations and p-adic comparison",
                "Harmonic analysis, L-functions, trace formulas and transfer",
                "Geometric Langlands, tensor rank and placement",
                "Adelic comparison, source audits, replication and an original defense"
            ][i], 9.7, "Body", MUTED)
        self.rule(A, 652, Z)
        self.text(A, 674, "50% new math", 14.3, "Title", FOREST)
        self.text(A+178, 674, "30% Lean", 14.3, "Title", "#484185")
        self.text(A+354, 674, "20% research", 14.3, "Title", "#884622")
        self.para(A, 694, Z, "There are 450 math lessons, 270 Lean labs and 180 investigations by main activity. The three groups under each trial are SkillPaks. The four numbers in each group are its readings.", 10.2, 13.6)
        self.text(A, 732, "Volumes  /  pp. 2-10", 9.3, "Bold", FOREST, link="#book12")
        self.text(A+178, 732, "Final defense  /  p. 11", 9.3, "Bold", FOREST, link="#defense")
        self.text(A+354, 732, "Stripe record  /  p. 12", 9.3, "Bold", FOREST, link="#record")


    def book(self, plan, k, links):
        b = plan["books"][k]
        start = 1101 + 100*k
        levels = [l for l in plan["levels"] if start <= bounds(l)[0] < start+100]
        require(len(levels) == 4, "Reflow the volume for its new level count")
        m, l, r = MIX[k]
        self.start(f"book{k+12}", b["roman"] + " · " + b["title"],
                   f'VOLUME {b["roman"]}    /    {start}-{start+99}', f'{10*m} MATH     {10*l} LEAN     {10*r} RESEARCH')
        self.text(A, 75, b["title"], 24, "Title", FOREST)
        self.text(A, 96, b["question"], 11, "Body", INK, fit=10)
        self.text(A, 117, "Try first", 9.7, "Bold", FOREST)
        self.text(A+55, 117, b["warmup"], 9.9, "Body", MUTED, fit=9.1)
        self.text(A, 133, "Refresh", 9.7, "Bold", FOREST)
        for j, n in enumerate(b["review"]):
            self.text(A+55+72*j, 133, f"Lesson {n}", 9.7, "Body", FOREST, link=links[n])
        self.text(A+272, 133, "Refresh and From links open the live course", 9.3, "Body", MUTED, align="right")
        self.text(A, 153, f"At {start+99}", 9.7, "Bold", FOREST)
        self.para(A+55, 153, Z, b["defense"], 9.8, 12.4)
        for j, level in enumerate(levels):
            self.level(plan, level, 177+j*142, links)

    def level(self, plan, level, y, links):
        n = level["number"]
        start, end = bounds(level)
        b = belt_for(plan, n)
        stripe, total = n-b["first"]+1, b["last"]-b["first"]+1
        color = b["ink"]
        self.block(A, y, D, 26, b["tint"], 4)
        self.block(A, y, 40, 26, color, 4)
        self.text(A, y+17, f"L{n}", 11.3, "Bold", WHITE, right=A+40, align="center")
        self.text(A+49, y+17, level["title"], 11.7, "Bold", INK, right=Z-172, fit=10.3)
        self.text(Z-167, y+17, f'{b["color"]}   {stripe}/{total}', 10, "Bold", color, right=Z-87, align="right")
        self.stripes(Z-11, y+5, total, stripe, color, "#ffffff")
        self.text(A+2, y+41, f"{start}-{end}", 9.6, "Bold", color)
        topics = "   /   ".join(u["title"] for u in level["units"])
        self.para(A+68, y+41, Z, topics, 9.6, 11.3, 2, MUTED)
        self.text(A+2, y+69, "Trial", 10, "Bold", color)
        self.text(A+2, y+82, f"{n*100:,} XP", 9, "Body", MUTED)
        prior = level["revisit"]["prior"]
        self.text(A+2, y+95, f"From {prior}", 8.8, "Body", FOREST, right=A+66, link=links[prior])
        self.para(A+68, y+69, Z, level["trial"], 10, 12.1, 3)
        for k, pak in enumerate(level["paks"]):
            x = A+2+178*k
            right = x+171
            self.text(x, y+111, f"{k+1}   {pak['title']}", 9.5, "Bold", FOREST, right=right, fit=8.6)
            self.text(x, y+125, "   ·   ".join(map(str, pak["readings"])), 9.4, "Body", MUTED, right=right)

    def defense(self):
        self.start("defense", "The Grand Unified Defense", "PLATINUM VI", "LEVEL 60    /    LESSON 2000")
        self.text(A, 86, "The Grand Unified Defense", 29, "Title", FOREST)
        self.para(A, 114, Z, "Give a precise translation between two descriptions of the same object. Predict something a second reader can check. Explain what your translation leaves out.", 12, 16)
        self.text(A, 164, "Choose one investigation", 18, "Title", FOREST)
        prompt = [
            ("01   /   The same eight points", "For the running curve, a count of eight gives trace -2 at 5 and trace 0 at 7. Rebuild both Euler polynomials. Predict a coefficient at a new good prime from the modular form and check it by counting. State the theorem that extends the match."),
            ("02   /   A point at infinity", "Start with a curve in two charts. Remove one fiber and predict the change in its point counts over several extensions. Reconstruct the missing factor and explain the correction using an alternating trace."),
            ("03   /   One common choice", "Give two places with conflicting local optimizers. Find a single admissible choice and measure the loss. Change the order of the quantifiers. Say which statement the small calculation can support and where the source needs more.")
        ]
        for i, (title, description) in enumerate(prompt):
            y = 183+i*86
            self.block(A, y, D, 77, PALE if i != 1 else PARCHMENT, 6)
            self.text(A+13, y+19, title, 11, "Bold", FOREST)
            self.para(A+13, y+37, Z-13, description, 10.2, 13.8, 3)
        self.text(A, 476, "What a second reader should be able to do", 17.5, "Title", FOREST)
        for i, (title, detail) in enumerate([
            ("Restate", "Find the objects, the allowed inputs and the exceptional places in your paper. Mark every theorem you assume and every result you prove."),
            ("Reproduce", "Start from your archived files and commands. Check a Lean lemma, inspect its axioms and see a deliberately false variant fail for the expected reason."),
            ("Challenge", "Choose a case you did not see in advance. Keep the answer sealed until you make a prediction. Change one hypothesis and ask which implication breaks."),
            ("Conclude", "Separate finite evidence from a theorem. Explain a failed replication or prove a counterexample with the same care as a positive result.")
        ]):
            y = 500+43*i
            self.text(A, y, title, 10.7, "Bold", FOREST)
            self.para(A+89, y, Z, detail, 10.4, 13.9, 2)
        self.rule(A, 667, Z)
        self.text(A, 690, "The goal is a defensible result with an explicit boundary.", 14.5, "Italic", FOREST)
        self.para(A, 712, Z, "A careful replication, a counterexample or a small new lemma can all qualify. Submit a short paper, a Lean file and the reproduction record. XP tracks practice. A reader evaluates the argument.", 10.6, 14.2, 2, MUTED)


    def record(self, plan):
        self.start("record", "My stripe record", "SKILLPAKS", "PERSONAL RECORD    /    2,400 TO 6,000 XP")
        self.text(A, 82, "My stripe record", 28, "Title", FOREST)
        self.text(A+301, 81, "Name", 10, "Bold", MUTED)
        self.rule(A+336, 83, Z, MUTED)
        self.para(A, 111, Z, "Check one circle for each SkillPak you solve and explain. Fill the stripe under the circles when you defend a new case. Each mark earns 25 XP. A complete level earns 100 XP.", 11.1, 15)
        self.text(A, 152, "Start after Black IV. Your Level 20 Black Belt is permanent.", 10.2, "Bold", FOREST)
        for i, b in enumerate(plan["belts"]):
            y = 171+i*72
            n = b["last"]-b["first"]+1
            self.block(A, y, 109, 62, b["ink"], 6)
            self.text(A+10, y+19, b["color"], 12.5, "Bold", WHITE)
            self.text(A+10, y+36, f"{n} stripes", 9.6, "Body", WHITE)
            self.text(A+10, y+51, f'{b["last"]*100:,} XP', 9.6, "Bold", WHITE)
            for k in range(n):
                x = A+121+k*410/n
                w = 410/n-3
                self.block(x, y, w, 62, b["tint"], 4)
                x0 = x + w/2
                self.text(x, y+15, f'L{b["first"]+k}', 10.3, "Bold", INK, right=x+w, align="center")
                self.c.setFillColor(HexColor(WHITE))
                self.c.setStrokeColor(HexColor(INK))
                self.c.setLineWidth(.8)
                for dx in (-12, 0, 12):
                    self.c.circle(x0+dx, H-y-29, 4.1, fill=1, stroke=1)
                self.c.rect(x0-16, H-y-52, 32, 10, fill=1, stroke=1)
        self.text(A, 629, "My next question", 16.8, "Title", FOREST)
        self.text(A, 652, "Which claim will I test, and who will choose the new case?", 10.7, "Body", MUTED)
        for y in (680, 707, 734):
            self.rule(A, y, Z, "#adbfb5")

    def finish(self):
        require(self.p == 12, "Page count drifted")
        self.c.save()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--fonts", type=Path, required=True, help="Directory with Georgia and Segoe UI")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    plan = read_plan()
    links = validate(plan)
    guide = Guide(args.fonts, args.output)
    guide.cover(plan)
    for k in range(len(plan["books"])):
        guide.book(plan, k, links)
    guide.defense()
    guide.record(plan)
    guide.finish()
    print(f"12 pages, 36 trials, 108 SkillPaks and a stripe record in {args.output}")


if __name__ == "__main__":
    main()
