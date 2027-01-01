# TENSOR acceptance record

## Promise and scope

Gio Della-Libera maintains TENSOR. A reader with undergraduate algebra can
[open a first lesson](one-curve.html), change the field and predict a new
point count. An instructor can teach from the extracted folder. Use Python
3.12 or later for the offline checks. Browser use requires no installation
beyond a current web browser. The [license](LICENSE.md) distinguishes original
course content, software and external readings.

## Volume XI verification

Start with [the Volume XI release record](context/waves/2027-01-01-volume-xi/WAVE.md) for the exact input, environment, commands and remaining evidence. The first ten books retain their original acceptance evidence below.

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
| --- | --- | --- | --- |
| Usable lesson sequence | Run `python -X utf8 check_repository.py` and the [lesson browser checks](context/waves/2027-01-01-volume-xi/pulses/01-seminar.md). | All 1,100 lessons and concepts agree with the curriculum. Each new page clears the rubric and offers fresh practice. | 1,100 reviews and examples passed. The new mean is 30.32/32. Nine paths, 16,256 lab states and all 800 illustrated lessons from IV through XI passed the browser checks. |
| Proof and counterexample | Compare the twenty excerpts with [the course file](proofs/Seminar.lean). Compile and run the [wrong-sign test](context/waves/2027-01-01-volume-xi/pulses/01-seminar.md#source-reading-and-small-proofs). | Lean 4.34.1 accepts all twenty proofs and rejects the false claim. | The positive and negative checks passed. Two proofs use `propext`. The research sources were checked separately as text. |
| Carry an old character forward | Import a Level 20 character and finish the [full campaign](context/waves/2027-01-01-volume-xi/pulses/02-skillpaks.md). | Resume with Black Belt and all 2,000 XP. Previewing a level leaves rank unchanged. | The save survived on the original profile and a fresh one. A full run reached 2,400 XP through 72 SkillPaks and 24 trials. |
| Offline and hosted distribution | [Build twice](context/waves/2027-01-01-volume-xi/pulses/03-edition.md), extract, disconnect and read the final workshop. Rebuild the old edition at its pin. | Preserve the old download and deliver all student material, including the eighth handout. | Two identical 1,251-file ZIPs passed. The 1,137-file original matched its published checksum. The oral guide and SkillPaks stay separate. |
| Find the next lesson | Replay [the 18 searches](context/waves/2027-01-01-volume-xi/pulses/04-release.md) and substitute the old workshop for the hit at 1001. | The correct capture passes. The wrong link and an altered query fail. | All 14 ranked targets were in range, 12 first. The bad captures exited 1 and 2. |
| Reader compatibility | [Export and compare catalogs](context/waves/2027-01-01-volume-xi/pulses/03-edition.md#staged-folio-edition). | Keep every existing identity and route in order. | The consumer read 2,321 works. All 2,109 earlier IDs and 109 earlier sequences survived. Two linked lists preserve the order of the 48-step path. |

The [course checkpoint](https://github.com/giodl73-repo/TENSOR/commit/394ea5bb21e84da9dae52b7fa06480ff3f06198f) passed the [release checks](context/waves/2027-01-01-volume-xi/pulses/04-release.md) on Windows with Python 3.12.10, Node 24.16, Edge 159.0.4402.78 and Playwright 1.66.0. Codex reviewed the rendered material and results on 2027-01-01 UTC.

Editorial readiness and successful software checks leave independent proof review, a second instructor's marking, delayed recall and physical-device use open.

## Original 1,000-lesson verification

| Requirement | Fixture and exact steps | Expected outcome | Observed outcome and evidence |
| --- | --- | --- | --- |
| One useful task | Run `python count_points.py 5 7` and compare with [the curve](one-curve.html). | Eight points at each prime. The traces differ. | Eight twice, traces −2 and 0. [Course evidence](context/waves/2027-01-01-standalone-course/pulses/pulse-01.md). |
| One failure and recovery | Run `python count_points.py 9`, repeat with 2, then retry with 5 and 7. | Each invalid field order exits 2 with the odd-prime diagnostic. Valid inputs succeed. | Both refused correctly. The retry returned the expected counts with exit 0. The [offline check](check_repository.py) repeats this test. |
| Independent distribution | Run `python package_course.py` twice outside RADIX. Compare the ZIP entries and digest. | The course opens from one folder. The bundle includes its license and seven handouts. | The initial build reached outside the checkout. With the [local license](LICENSE.md) the builds read back 1,137 identical entries. The [delivery record](context/waves/2027-01-01-standalone-course/pulses/pulse-04.md) separates the initial download and the navigation update. |
| Browser and reader | Use the [browser and staged edition commands](context/waves/2027-01-01-standalone-course/pulses/pulse-02.md). | The eight paths and 1,000 concepts work in both script modes. Preserve reader identities. | Path checks and 15,476 lab states passed. All 2,109 earlier IDs and 109 route sequences survived. |
| Find a lesson or card | Use the [original search replay](context/waves/2027-01-01-standalone-course/pulses/pulse-05.md). Try 400, 401, “cofinite” and 1001. | Recover the two different lessons, distinct cards and an honest empty result. | All fourteen cases passed. Ten ranked cases met the requested bound. [Negative tests](context/waves/2027-01-01-standalone-course/pulses/pulse-05.md) caught a wrong destination and a changed query. |
| Pilot separation | Run `python check_seminar.py` and the [seminar browser test](context/waves/2027-01-01-standalone-course/pulses/pulse-03.md). | The preview links to the assigned readings and prints a question without its key. | Twenty readings, thirty counts and six views passed. The student print proof occupied one sheet. |
| Optional progression | Play [SkillPaks](skillpaks/index.html) with the [pilot fixtures](context/waves/2027-01-01-standalone-course/pulses/pulse-06.md). | Each color spans four levels. A new case and explanation earn credit once. | The browser reached Black Belt at 2,000 XP. Practice, side quests and replay awarded no additional XP. The student ZIP stayed identical. |

Tested revision: TENSOR `b2c097866cfc60cdfaceaca308399d35eed4dbd4` for navigation, package and search, following `825a7401b84750e017fb0f850bc278d760318f89` in [the standalone wave](context/waves/2027-01-01-standalone-course/WAVE.md).
Pilot revision: TENSOR `8d4104c2b6c72a8382f86e885e5621e115a3a1c4` for the separate SkillPaks journey and staged site checks.
Environment and tool versions: Windows, Python 3.12.10, Node 24.16, Playwright 1.66.0, Edge 159.0.4402.78.
Reviewer and review date: Codex, automated checks and rendered-page inspection, 2027-01-01 UTC.
Decision and open evidence: The public course, local package and staged reader passed. [Public delivery](context/waves/2027-01-01-standalone-course/pulses/pulse-04.md) is checked separately. A mounted library, physical Android use, independent mathematical review, Lean verification, an axiom audit and a classroom trial remain open.
