# 03 · The Hall of Mirrors

Input `faf067c5b7292c21a90e3fb2d020a2c1842484a8` plus
[the reviewed lessons](02-recovery.md). Compare the [local adventure](../../../../skillpaks/index.html#level-25)
with the [twelve Recovery stops](../../../../recovery-path.html).
A trial earns one stripe. The active level and the number earned are
separate. A returning seminar graduate starts at Red I with 2,400 XP,
zero Red stripes, four Black stripes and the original Level 20 award.

| Trial | New test | Independent calculation |
| --- | --- | --- |
| 25 | Prove the formula for a new shear and compare fixed spaces. | Four steps at height one move the first coordinate by 12. |
| 26 | Decompose the action on nine ordered pairs. | The row (9, 1, 0) contains three planes, two trivial lines and a sign line. |
| 27 | Recover a row from 59, 7 and 13, then lose a class. | The root counts are 3, 1 and 0. A row of (11, 1, −4) contains five planes. Replacing one by two lines changes only the last reading. |
| 28 | Compare two actions of a group of order three in characteristic three. | The unit shear fixes three of nine vectors and moves six. Its line and quotient are both trivial. |

## Checks

    py -3.12 -X utf8 skillpaks.py --write
    py -3.12 -X utf8 skillpaks.py
    node check_skillpaks_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

The [builder](../../../../skillpaks.py) found 335 distinct readings in
84 SkillPaks and a home for every unit. It recomputed 67 integer questions
and 28 trial answers and checked the form of 17 choice questions. A human
reader still needs to evaluate the mathematical explanations.

The region keeps its [planned name](../../../../docs/proposals/graduate/plan.json),
The Hall of Mirrors. Its landscape is Vermilion Canyon.

The [browser run](../../../../check_skillpaks_browser.cjs) used isolated
profiles. It tested the three class suggestions, 120 stamps, practice at
a future level, failed attempts, replay, keyboard controls, discarded
imports and invalid data. Level 20 resumed at 21. A version-one file with
24 completed defenses resumed at 25, retained the journal, class and
stamps, and earned 25 XP for V1. Clearing 28 gave 2,800 XP, four Red
stripes and the ruby prism. The two written defenses remained accessible.
No reader's actual save was used.

An initial loopback run timed out at the Level 21 preview. A dedicated
test repeated links to 1, 20, 21, 24, 25 and 28, plus the invalid 29.
The direct links kept the original empty save. All thirteen loads
passed on the original build and again with the final region title.
The full campaign passed on the [final local site](04-edition.md#local-edition)
and directly from disk. The timeout was not reproduced. The original
time limit and all assertions remain in place.

    node .local/volume-xii/deep-links.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:62733/ "The Hall of Mirrors"

All seven maps passed at 320, 390, 720, 768, 1024 and 1440 px, with doubled
text at 720 and 768. The [player guide](../../../../docs/skillpaks.md)
explains how to transfer progress and which parts rely on self or peer
review. Ask a returning learner to find the next task and explain why
losing one conjugacy class can invalidate a comparison.

## Map artwork

The built-in image generator produced the original landscape for
[Vermilion Canyon](../../../../skillpaks/maps/canyon.webp). The PNG was
converted to 2098 × 750 WebP using FFmpeg with `-c:v libwebp -q:v 87 -compression_level 6 -frames:v 1`.
The 508,504-byte asset has SHA-256
`e00b85bdb8049af95ca88895304ae1e5727a517cfea99af1765b2af81db3335f`.
The game supplies the level buttons, station names and alternative text.

<details>
<summary>Image prompt</summary>

Stylized concept art for an original educational adventure map. Create a very wide 2.8 to 1 panoramic landscape, edge to edge, no words, letters, badges, markers, people, borders, frames or interface. A red sandstone canyon in early dawn light with a deep turquoise river far below, scarlet maples, little gold lamps, pale morning fog, fine silhouetted mountain ridges receding in violet. A single bright cream flagstone path snakes up and across the view from the lower left to upper right on elegant slender golden stone viaducts, connecting exactly four visually distinct, readable landmarks. At 12% across, 62% down, a short red arched bridge through a tall slanted stone gate. At 37% across, 48% down, a circular classical amphitheater of cream marble and red pillars. At 62% across, 37% down, a cluster of three tall narrow signal towers with copper roofs. At 86% across, 24% down, a hilltop academy of white sandstone holding one giant luminous faceted ruby prism beneath an open brass dome. Empty sky and distant mountains in the upper left, river and foliage lower right. Elegant detailed hand-inked and gouache-painted storybook atlas, crisp dark contours, luminous windows, tiny botanical details, cinematic light. A landscape painting, not an overhead diagram, seamless and expansive with the four connected landmarks as the subject.

</details>
