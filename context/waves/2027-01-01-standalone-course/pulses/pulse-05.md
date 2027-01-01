# Pulse 05 · Search across the handoff

## Inputs

On TENSOR `b2c097866cfc60cdfaceaca308399d35eed4dbd4` use the
[search plan](../../../../docs/search/plan.json), fixed before the capture.
Its SHA-256 with LF endings is
`e8141914b245df6f391e6cceb2a4242f6df7817740c8be10fc8064e769c687de`.
The [reproduction steps](../../../../docs/search/README.md) use CHARTER
`fde6a330c0ea7bb57b070b1046087ed0fa24ed22`. This is a test dependency.
No course page needs a Rust installation.

    node capture_search.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    charter-search docs/search/plan.json .local/search/results.json

The rendered curriculum and concept lists contained 1,000 entries each.
All 14 cases passed. The search for 400 found the old workshop, 401 found
the new first lesson and “401 four dots” led to that same example. The
searches for 1001, “401 500” and “xylophone coefficient” showed no results.
All ten ranked targets were within the specified bounds, nine first and one
second. The first two results for “cofinite” had different titles and links.

## Rejection and recovery

Make a scratch copy of the observations. In `lesson-resume`, replace the
first hit with the one for `lesson-original-end`. Run the same checker with
the scratch copy as its second argument. Exit 1 named the forbidden workshop
and missing destination. Change that record's query to 402. Exit 2 reported
a query mismatch. The original capture passed again with exit 0.

An independent installation of Playwright 1.66.0 under `.local/browser`
reproduced the same summary. Keep curricular order and revisit the thresholds
when new volumes or concept cards change a result. No claim about how
quickly a student can find a concept follows from an automated position.
