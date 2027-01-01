# 03 · The Harbor of Bells

## What counts as a stripe

Begin with a Level 28 version-one character from [Volume XII](../../2027-01-01-volume-xii/WAVE.md),
base `31c5e78575c9510acf8341d7320ca3680d6076da`. It has 2,800 XP,
the Black Belt, eclipse dial and ruby prism. Opening the eighth map
should select Level 29 with zero of six Copper stripes. Three new
SkillPaks and one trial add 100 XP. [Level 32](https://giodl73-repo.github.io/TENSOR/skillpaks/#level-32)
brings the total to 3,200 XP. Copper IV leaves two stripes open.

The [catalog](../../../../skillpaks.py) encodes the belt capacities.
The [campaign](../../../../skillpaks/campaign.js) calculates the first
level and the earned stripes from that array, then limits the last
playable level to the available trials. It derives rank and XP from
the existing save. Practice, side quests and the planning slider leave
the earned amount alone.

## Four new problems

| Level | Trial | Independent check |
| --- | --- | --- |
| 29 | The flooded lock | The branch 1 modulo 3 lifts to 4 and then 22. Compare with x² = 63. Six solutions modulo 27 lead to two 3-adic roots by rescaling and lifting two simple roots of u² = 7. |
| 30 | The silent molds | Weight the lost dimensions by the lower group orders. The total and Swan numerators are 32 and 20 with denominator 4. Two lines survive. |
| 31 | A reversed chime | Three of the five targets have even valuation. In degree three, an input of depth −1 gives powers 49 and 7 on residues. |
| 32 | The missing bell | 2/5 reduces to 8 modulo 19. At −38/5 the signed unit at 19 is 11, a square. The real sign cancels the product away from 19. |

The first draft reused the multiple-root obstruction from 1210. The
replacement requires a second lifting argument after removing a factor
of three. The short answer and the longer defense exercise different
steps. A person still has to evaluate the reasoning.

## Browser evidence

    $chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    py -3.12 -X utf8 skillpaks.py --write
    py -3.12 -X utf8 skillpaks.py
    node check_skillpaks_browser.cjs C:/src/FOLIO $edge
    node check_skillpaks_browser.cjs .local/browser $chrome

Run the writer in a candidate copy and compare the generated catalog.
The catalog contains 77 integer checks, 19 multiple-choice encounters,
32 trials, 383 distinct main readings and 130 side quests.
The [browser test](../../../../check_skillpaks_browser.cjs) imports the
original Level 20, 24 and 28 save formats, checks progress and earns
one new credit. A new character plays through every trial. The tests
also cover wrong answers, locked trials, preview, duplicate credit,
role recommendations, all stamps, reload, canceled and invalid imports,
denied storage and print.

The first pass found a missing workshop link in the route library.
Added the Volume XIII exam. Screenshots at 320, 390, 760, 980 and
1250 pixels exposed split color labels. Reflowed the tabs and added a
check for broken words. A trial import test needed to close the previous
success dialog before choosing Character. Edge and Chrome completed
all eight maps, nine viewport and text combinations including 200%
text, eleven paths and First Class. The revised Tide house problem
passed the key check and a fresh Chrome playthrough. The next planned
level has no pin and cannot receive an extra credit.

## Map artwork

The [harbor panorama](../../../../skillpaks/maps/harbor.webp) is original
built-in ImageGen output converted with FFmpeg to a 2098 × 749 WebP at
quality 88. The 503,324-byte asset has SHA-256
`86b263d25b859ac2beb26beb845676647310006849b9d1ab86862480b01c6085`.
The four interactive buttons, labels and progress indicators are HTML.
The two distant buildings give a visual destination for Volume XIV.

<details>
<summary>Image prompt</summary>

Stylized concept art for an original educational adventure map. A very wide 2.8 to 1 panoramic landscape, edge to edge. The Harbor of Bells at sunset, in a hand-inked gouache storybook atlas style with confident contours, airy perspective and bright glints on oxidized copper and burnished bronze. Seen from a high hillside looking down across a crescent of sparkling turquoise sea. The eye follows a sinuous pale stone harbor road and short arched bridges climbing from lower left to upper right, linking six visually distinct landmarks on successive terraces. At 10% across, 68% down, a small round copper-roofed tide house on a wooden jetty with a huge brass measuring wheel. At 26% across, 57% down, a glowing brick foundry with two chimneys. At 42% across, 50% down, a single grand arch with one large suspended bronze bell. At 58% across, 40% down, a copper-domed navigation hall with a brass armillary on top. At 74% across, 35% down, a glass winter garden. At 90% across, 24% down, a tall hilltop belfry shining in warm sunlight. Upper left is calm open sky and haze with faint distant purple islands. Lower right is luminous teal water, two small white-sailed fishing boats, warm reflections and dark cypress trees on the near shore. Atmospheric, adventurous, elegant, readable as a miniature landscape. No lettering, words, readable signs, numbers, characters, people, emblems, flags, pins, dotted trails, labels, border, watermark or interface.

</details>

Ask a returning learner to explain why the fourth Copper stripe does
not complete the belt. A physical-device and classroom trial remains open.
