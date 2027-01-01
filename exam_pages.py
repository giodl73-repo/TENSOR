"""Shared print layout for the cumulative examinations. Coordinates start at the top left."""

from argparse import ArgumentParser
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


INK, GREEN, RUST = "#153b34", "#086553", "#963e1a"
MINT, SAND, RULE = "#e8f2eb", "#f9ecde", "#92a79d"
WIDTH, HEIGHT = letter
LEFT, RIGHT = 43, WIDTH - 43


def options(description, filename):
    parser = ArgumentParser(description=description)
    parser.add_argument("--fonts", type=Path, required=True, help="Directory with Georgia Bold and Segoe UI")
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "output" / "pdf" / filename)
    return parser.parse_args()


class Exam:
    def __init__(self, fonts, output, volume, number, title, subject, parts=4, imprint=None):
        for family, name in (("Body", "segoeui"), ("Bold", "segoeuib"), ("Title", "georgiab")):
            pdfmetrics.registerFont(TTFont(family, str(fonts / (name + ".ttf"))))
        output.parent.mkdir(parents=True, exist_ok=True)
        self.doc = Canvas(str(output), pagesize=letter, invariant=1, lang="en-US")
        self.doc.setTitle(f"{title} | TENSOR · Volume {volume}")
        self.doc.setAuthor(imprint or "TENSOR / RADIX")
        self.imprint = imprint or "RADIX   /   TENSOR"
        self.doc.setSubject(subject)
        self.header = f"TENSOR    /    {volume}     +     WORKSHOP {number}"
        self.title = title
        self.n = 0
        self.parts = parts
        self.total = 0
        self.marks = {}
        self.y = 0

    def label(self, x, y, text, size=11.2, face="Body", color=INK, right=RIGHT):
        if x + pdfmetrics.stringWidth(text, face, size) > right + 0.1:
            raise ValueError(f"Text extends beyond {right}: {text}")
        missing = set(map(ord, text)) - set(pdfmetrics.getFont(face).face.charWidths)
        if missing:
            raise ValueError(f"Missing glyphs in {face}: {list(map(chr, missing))}")
        self.doc.setFont(face, size)
        self.doc.setFillColor(HexColor(color))
        self.doc.drawString(x, HEIGHT-y, text)

    def rule(self, y, start=LEFT, stop=RIGHT, color=RULE, weight=0.5):
        self.doc.setStrokeColor(HexColor(color))
        self.doc.setLineWidth(weight)
        self.doc.line(start, HEIGHT-y, stop, HEIGHT-y)

    def panel(self, x, y, w, h, color):
        self.doc.setFillColor(HexColor(color))
        self.doc.roundRect(x, HEIGHT-y-h, w, h, 4, fill=1, stroke=0)

    def page(self, title, subtitle):
        if self.n:
            self.close_page()
        self.n += 1
        teacher = self.n > self.parts
        kind = "TEACHER KEY" if teacher else "STUDENT PAPER"
        anchor = f"sheet-{self.n}"
        self.doc.bookmarkPage(anchor)
        self.doc.addOutlineEntry(f"{kind.title()} · {title}", anchor)
        self.rule(32, color=GREEN, weight=3)
        self.label(LEFT, 52, self.header, 9.7, "Bold", GREEN)
        self.label(475, 52, kind, 9.7, "Bold", RUST)
        self.label(LEFT, 87, title, 26, "Title")
        self.label(LEFT, 110, subtitle, 11.3)
        self.rule(748)
        self.label(LEFT, 767, f"{self.imprint}    ·    {self.title}", 9.3, "Bold", GREEN)
        self.label(526, 767, f"{self.n}   /   {2*self.parts}", 9.3, "Bold", RUST)
        self.y = 130

    def close_page(self):
        if self.y > 747:
            raise ValueError(f"Page {self.n} ends at {self.y:.1f}")
        self.doc.showPage()

    def save(self):
        self.close_page()
        if self.n != 2*self.parts or self.total != 100 or self.marks:
            raise ValueError(f"Unexpected pagination or points: {self.n}, {self.total}, {self.marks}")
        self.doc.save()

    @staticmethod
    def wrap(text, width, size, face="Body"):
        lines = []
        for paragraph in text.split("\n"):
            current = ""
            for word in paragraph.split():
                candidate = (current + " " + word).strip()
                if current and pdfmetrics.stringWidth(candidate, face, size) > width:
                    lines.append(current)
                    current = word
                else:
                    current = candidate
            lines.append(current)
        return lines

    def note(self, title, text, warm=False):
        size, gap = 11.1, 15
        lines = self.wrap(text, RIGHT-LEFT-26, size)
        height = len(lines)*gap+37
        self.panel(LEFT, self.y, RIGHT-LEFT, height, SAND if warm else MINT)
        self.label(LEFT+13, self.y+18, title, 10, "Bold", RUST if warm else GREEN)
        for i, line in enumerate(lines):
            self.label(LEFT+13, self.y+35+i*gap, line, size, right=RIGHT-13)
        self.y += height+14

    def item(self, number, title, points, text, lines=0):
        if self.n <= self.parts:
            if number in self.marks:
                raise ValueError(f"Duplicate task {number}")
            self.marks[number] = points
            self.total += points
        elif self.marks.pop(number, None) != points:
            raise ValueError(f"Inconsistent marks for {number}")
        self.label(LEFT, self.y+14, number, 11, "Bold", RUST, 69)
        self.label(73, self.y+14, title, 14, "Title", right=509)
        self.label(524, self.y+14, f"{points} PTS", 9.5, "Bold", GREEN)
        self.y += 35
        for line in self.wrap(text, RIGHT-73, 11.3):
            self.label(73, self.y, line, 11.3)
            self.y += 15.5
        for _ in range(lines):
            self.rule(self.y+8, start=73)
            self.y += 19
        self.y += 7

    def table(self, widths, rows):
        if sum(widths) != RIGHT-LEFT:
            raise ValueError("Columns must fill the page width")
        for i, row in enumerate(rows):
            x = LEFT
            for w, value in zip(widths, row, strict=True):
                self.panel(x, self.y, w-2, 24, INK if not i else MINT if i % 2 else SAND)
                self.label(x+9, self.y+16.5, value, 10.6, "Bold" if not i else "Body",
                           "#ffffff" if not i else INK, x+w-7)
                x += w
            self.y += 26
        self.y += 12
