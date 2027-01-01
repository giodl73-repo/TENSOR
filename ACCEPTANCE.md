# TENSOR acceptance record

## Promise and scope

Gio Della-Libera maintains TENSOR. A reader with undergraduate algebra can
[open a first lesson](one-curve.html), change the field and predict a new
point count. An instructor can teach from the extracted folder. Use Python
3.12 or later for the offline checks. Browser use requires no installation
beyond a current web browser. The [license](LICENSE.md) distinguishes original
course content, software and external readings.

## Verification

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
| --- | --- | --- | --- |
| One useful task | Run `python count_points.py 5 7` and compare with [the curve](one-curve.html). | Eight points at each prime. The traces differ. | Eight twice, traces −2 and 0. [Course evidence](context/waves/2027-01-01-standalone-course/pulses/pulse-01.md). |
| One failure and recovery | Run `python count_points.py 9`, repeat with 2, then retry with 5 and 7. | Each invalid field order exits 2 with the odd-prime diagnostic. Valid inputs succeed. | Both refused correctly. The retry returned the expected counts with exit 0. The [offline check](check_repository.py) repeats this test. |
| Independent distribution | Run `python package_course.py` twice outside RADIX. Compare the ZIP entries and digest. | The course opens from one folder. The bundle includes its license and seven handouts. | The initial build reached outside the checkout. With the [local license](LICENSE.md) the builds read back 1,137 identical entries. The [delivery record](context/waves/2027-01-01-standalone-course/pulses/pulse-04.md) separates the initial download and the navigation update. |
| Browser and reader | Use the [browser and staged edition commands](context/waves/2027-01-01-standalone-course/pulses/pulse-02.md). | The eight paths and 1,000 concepts work in both script modes. Preserve reader identities. | Path checks and 15,476 lab states passed. All 2,109 earlier IDs and 109 route sequences survived. |
| Find a lesson or card | Use the [search replay](docs/search/README.md). Try 400, 401, “cofinite” and 1001. | Recover the two different lessons, distinct cards and an honest empty result. | All fourteen cases passed. Ten ranked cases met the requested bound. [Negative tests](context/waves/2027-01-01-standalone-course/pulses/pulse-05.md) caught a wrong destination and a changed query. |
| Pilot separation | Run `python check_seminar.py` and the [seminar browser test](context/waves/2027-01-01-standalone-course/pulses/pulse-03.md). | The preview links to the assigned readings and prints a question without its key. | Twenty readings, thirty counts and six views passed. The student print proof occupied one sheet. |
| Optional progression | Play [SkillPaks](skillpaks/index.html) with the [pilot fixtures](context/waves/2027-01-01-standalone-course/pulses/pulse-06.md). | Each color spans four levels. A new case and explanation earn credit once. | The browser reached Black Belt at 2,000 XP. Practice, side quests and replay awarded no additional XP. The student ZIP stayed identical. |

Tested revision: TENSOR `b2c097866cfc60cdfaceaca308399d35eed4dbd4` for navigation, package and search, following `825a7401b84750e017fb0f850bc278d760318f89` in [the active wave](context/waves/2027-01-01-standalone-course/WAVE.md).
Pilot revision: TENSOR `8d4104c2b6c72a8382f86e885e5621e115a3a1c4` for the separate SkillPaks journey and staged site checks.
Environment and tool versions: Windows, Python 3.12.10, Node 24.16, Playwright 1.66.0, Edge 159.0.4402.78.
Reviewer and review date: Codex, automated checks and rendered-page inspection, 2027-01-01 UTC.
Decision and open evidence: The public course, local package and staged reader passed. [Public delivery](context/waves/2027-01-01-standalone-course/pulses/pulse-04.md) is checked separately. A mounted library, physical Android use, independent mathematical review, Lean verification, an axiom audit and a classroom trial remain open.
