# Pulse 06 · SkillPaks pilot

## Decision

On TENSOR `bd70b5081343a5fdcd90d52312bdcc895b8164b1`, the eight study
paths provide 59 four-lesson stops, with no character or progression between
paths. Include First Class to make 60 SkillPaks. Three make a level. Four
levels share a belt. Keep the [pilot](../../../../skillpaks/index.html)
separate from the ten reviewed books and the offline edition. The maintainer
authorized optional public distribution through a PR after checks pass.

## Teaching and browser fixtures

Use the [player guide](../../../../docs/skillpaks.md). At White I compare
eight points at five and thirteen, then test a proposed bilinear price on
a zero input. At Purple IV recover the polynomial at five by counting places
and multiplying roots. The reciprocal and the diagonal coefficient differ.
The class choice, die, prior checkmarks and replays cannot grant XP. A short
answer opens a worked comparison. Credit relies on a learner or partner
checking the reasoning.

On Windows with Python 3.12.10, Node 24.16, Playwright 1.66.0 and Edge,
use the search check's local Playwright installation.

    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    py -3.12 -X utf8 skillpaks.py --write
    node check_skillpaks_browser.cjs .local/browser $edge
    py -3.12 -X utf8 check_repository.py
    py -3.12 -X utf8 check_repository.py --site .local/skillpak-lab/site-02
    git diff --check
    git diff --cached --check

The browser finished all 60 SkillPaks and 20 trials, entering Gold at
400 XP, Green at 800, Blue at 1,200, Purple at 1,600 and Black at 2,000.
All three classes, out-of-order practice, wrong answers, repeated claims,
100 unique stamps, script-free entry, text at 200%, keyboard operation,
import cancellation, malformed and disabled storage, and export and reload
in a second profile were exercised. The final belt card occupied one Letter
page. It left field notes out. A course checkmark survived the playthrough.

A trial calculation initially used six in place of a square modulo eleven.
The explicit example now uses x = 4, giving five, whose negative has no
heights. The integer checks cover 48 encounters and all 20 trials. The
12 choice cases have distinct options. Direct counts at five, seven and
thirteen gave 8 each, then 32, 64 and 160. At five both routes gave
1 + 6T² + 25T⁴, with reciprocal coefficient −6 and diagonal −1.
The independent checks are described in [the checker](../../../../skillpaks.py).

## Remaining evidence

Verify the staged and public copies independently. Classroom use, a second
instructor's judgment on the defenses, physical touch devices and retention
a week later remain open. A solved short answer is not a proof check.
No change to a reviewed lesson, reader ID or stored course flag is intended.
