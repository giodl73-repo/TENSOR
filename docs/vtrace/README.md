# TENSOR verification map

| Requirement | Evidence |
| --- | --- |
| A student can recover from an invalid prime and repeat a point count. | [Offline runner](../../check_repository.py) checks both rejections and the counts at 5 and 7. |
| All 1,100 lessons have a matching reviewed hash and worked example. | [Review gate](../../check_lessons.py), [example checks](../../verify_examples.py) and the [lesson review](../../context/waves/2027-01-01-volume-xi/pulses/01-seminar.md). |
| A checkout builds a portable edition with its own notices. | [Package builder](../../package_course.py) reads every entry back. [Acceptance](../../ACCEPTANCE.md) records the missing-license failure, recovery and clean build. |
| Short paths, print and reader interactions survive the move. | [Browser and reader checks](../../context/waves/2027-01-01-volume-xi/pulses/03-edition.md). Physical Android and a classroom trial remain open. |
| A reader finds the old workshop, the first new lesson and the right concept. | [Search checks](../search/README.md) capture visible results for a frozen plan. [Recovery evidence](../../context/waves/2027-01-01-standalone-course/pulses/pulse-05.md) covers changed queries and a wrong destination. |
| The public course matches the student package. | [Delivery checks](../../check_delivery_browser.cjs) and [edition checks](../../context/waves/2027-01-01-volume-xi/pulses/03-edition.md) cover the download, checksum, three browser views and seminar. Verify [release status](../../context/waves/2027-01-01-volume-xi/WAVE.md) before relying on public delivery. |
| Existing FOLIO identities and related links survive. | [Catalog check](../../check_publication.py) with the previous reading catalog. A mounted library check is separate. |
| Ten oral meetings supplement the first seminar unit. | [Oral examples](../../check_seminar.py) and [browser check](../../check_seminar_browser.cjs) verify the twenty prior readings, linked lessons, experiment and print separation. |
| A reader graduates through four levels per color and can resume an earlier path. | [SkillPaks checks](../../check_skillpaks_browser.cjs) and [Black Belt evidence](../../context/waves/2027-01-01-volume-xi/pulses/02-skillpaks.md) cover all 24 levels, stamps, text size, replay and original v1 saves. |
| Pinned reading claims distinguish finite tests from theorem verification. | [gln](../../check_gln_sources.py) and [openai/math](../../check_openai_sources.py) compare source material. External proof and axiom reviews remain open. |
| Lesson excerpts match the downloadable Lean program. | [Excerpt comparison and optional audit](../../check_formal.py) with the [compiler and negative test](../../context/waves/2027-01-01-volume-xi/pulses/01-seminar.md#source-reading-and-small-proofs). |
| The graduate proposal maps a further 900 slots while the released course stays at 1100. | [Map validation](../proposals/graduate/plan.py) and [browser checks](../proposals/graduate/check_browser.cjs) cover lesson and stripe ranges, referrers, filters and the sample. The [planning wave](../../context/waves/2027-01-01-graduate-plan/WAVE.md) records edition isolation and pending review. |
