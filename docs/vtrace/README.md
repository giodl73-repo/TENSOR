# TENSOR verification map

| Requirement | Evidence |
| --- | --- |
| A student can recover from an invalid prime and repeat a point count. | [Offline runner](../../check_repository.py) checks both rejections and the counts at 5 and 7. |
| All 1,000 lessons have a matching reviewed hash and worked example. | [Review gate](../../check_lessons.py), [example checks](../../verify_examples.py) and the [first pulse](../../context/waves/2027-01-01-standalone-course/pulses/pulse-01.md). |
| A checkout builds a portable edition with its own notices. | [Package builder](../../package_course.py) reads every entry back. [Acceptance](../../ACCEPTANCE.md) records the missing-license failure, recovery and clean build. |
| Short paths, print and reader interactions survive the move. | [Browser and reader checks](../../context/waves/2027-01-01-standalone-course/pulses/pulse-02.md). Physical Android and a classroom trial remain open. |
| Existing FOLIO identities and related links survive. | [Catalog check](../../check_publication.py) with the previous reading catalog. A mounted library check is separate. |
| Additional teaching proposals stay outside the current course count. | [Seminar examples](../../check_seminar.py) and [pilot plan](../../context/waves/2027-01-01-standalone-course/pulses/pulse-03.md). |
| Pinned reading claims distinguish finite tests from theorem verification. | [gln](../../check_gln_sources.py) and [openai/math](../../check_openai_sources.py) compare source material. Proof and axiom reviews remain open. |
