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

A test initially used six in place of a square modulo eleven.
The explicit example now uses x = 4, giving five, whose negative has no
heights. The integer checks cover 48 encounters and all 20 trials. The
12 choice cases have distinct options. Direct counts at five, seven and
thirteen gave 8 each, then 32, 64 and 160. At five both routes gave
1 + 6T² + 25T⁴, with reciprocal coefficient −6 and diagonal −1.
The independent checks are described in [the checker](../../../../skillpaks.py).

## Delivery checks

The pilot implementation at `8d4104c2b6c72a8382f86e885e5621e115a3a1c4`
passed the offline and staging commands above. Serve the fresh staged
directory on loopback. Run the following from the checkout with
`$site` pointing to that server root, including the trailing slash.

    node check_delivery_browser.cjs .local/browser $edge $site
    node check_skillpaks_browser.cjs .local/browser $edge $site
    charter-repo check . --json

The site served 12 additional pilot assets. At 390 and 1,250 px with scripts
and 360 px without them, the original concept, curve and final workshop
remained usable. The new entry passed the campaign playthrough over HTTP,
including its script-free reading links. A local axe-core 4.14.1 pass
found mismatched map labels. After the labels changed, the eight settled
views had no reported violations, including the narrow map, First Class,
a challenge, side quest, library and character views. CHARTER found six
review roles and no findings.

All 1,000 lesson hashes and examples passed. The 1,137 entries in the ZIP
retained SHA-256
`3412fc8efc06f98825963d6b447aaca7e8b6d601f3d4bedd7c99954988fce155`.
Only the hosted home gains the pilot link.

## Public readback

[PR 1](https://github.com/giodl73-repo/TENSOR/pull/1) merged as
`eb3395a2c69ffade83670d3f5b5370e6b21b7f97`. The
[deployment](https://github.com/giodl73-repo/TENSOR/actions/runs/53110836759)
passed. All 1,152 staged files had the same bytes before and after the
merge. The public home, directory URL, 12 pilot files, seminar, ZIP and
checksum matched the merged build. The existing browser delivery checks
also passed on the public site.

    $site = "https://giodl73-repo.github.io/TENSOR/"
    node check_delivery_browser.cjs .local/browser $edge $site
    node check_skillpaks_browser.cjs .local/browser $edge $site

The first live run reached the pilot with the document still interactive
and its deferred scripts downloading. An immediate visibility assertion
ran too early. Waiting for the map to appear let the public playthrough
finish at 2,000 XP. Check the decoded map and its four controls on entry.
Give the pilot its own die icon to avoid an unsuccessful request to the
host's default icon. The follow-up check decodes the new icon separately.
A second local stage built with the same site command in a new directory,
`.local/skillpak-lab/site-03`, served 13 assets. A loopback server delayed
each request for `game.js` by 650 ms. The revised browser command passed
the map entry and the entire campaign under that delay. Both the original
site and this follow-up retained the course ZIP digest above.

## Remaining evidence

Classroom use, a second
instructor's judgment on the defenses, physical touch devices and retention
a week later remain open. A solved short answer is not a proof check.
No change to a reviewed lesson, reader ID or stored course flag is intended.
