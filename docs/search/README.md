# Checking what a reader finds

A reader finishing the RADIX edition should be able to find lesson 401 in
the larger course. A reader checking a source should be able to tell the
two cofinite comparisons apart. The first seminar lesson is 1001. A search
for 1100 should find the four-curve defense, 1101 should find the vector test
and 1200 should find the reconstruction defense. Searching for 1201 opens
the precision problem. Try “1296 Lean” for the norm lab and 1300 for the
global splitting defense. The first empty slot is 1301.

The [plan](plan.json) records twenty-eight questions for the lesson and concept
lists. The ID prefix selects a visible search box. A number is a lesson
number, so asking for 401 and 500 together has no match. Within a list,
matching results retain teaching order. A ranked check limits how far a
reader has to look. A distinct check requires both cards and different
visible titles. Empty checks use the full count.

## Reproduce the check

Use an unmodified checkout for the two search pages, study script and styles.
The course itself can be read without Node or Rust. To repeat this review,
use Node 24 with Playwright, a Chromium browser and a Rust toolchain. The
commands assume a sibling [CHARTER checkout](https://github.com/giodl73-repo/CHARTER/tree/fde6a330c0ea7bb57b070b1046087ed0fa24ed22)
at `fde6a330c0ea7bb57b070b1046087ed0fa24ed22`. Substitute the local browser executable.

    npm install --no-save --no-audit --ignore-scripts --prefix .local/browser playwright@1.66.0
    node capture_search.cjs .local/browser "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    cargo run --locked --manifest-path ../charter/projects/search/Cargo.toml -- docs/search/plan.json .local/search/results.json

The [browser adapter](../../capture_search.cjs) submits the exact queries at
390 px. It reads visible link destinations and titles, compares the full
visible count with the on-screen total, and records up to five hits per
query. The observations carry the tested Git revision. The adapter reads
no expected IDs when collecting hits. The [course workflow](../../.github/workflows/course.yml)
retains the plan, results and checker reports in its `charter-evidence` artifact.

## Volume XIII local results

At [the 1,300-lesson revision](https://github.com/giodl73-repo/TENSOR/commit/64ef67bc93dcd1e91a728424f7ed69e468ec6670),
Chrome and Edge returned identical results. All 28 checks passed. The
new queries for 1201, “1296 Lean”, 1300, “depth of a rational error”
and “abelian comparison with an evidence boundary” each found one result.
All 24 ranked destinations appeared within the requested window. See
[the two failure cases and restored capture](../../context/waves/2027-01-01-volume-xiii/pulses/05-checkpoint.md#search-and-recovery).

## Volume XII local results

At `bbcf89fa4f6831e53d522eb8a9e46dc98cb6e3b6`, all 23 cases passed.
Searching for 1101, “1196 Lean” and 1200 found the first Recovery
lesson, the multiplicity proof and the defense first. The shear and
reconstruction concept cards also came first. All 19 ranked results
were in range, 17 at rank one. The search for 1201 returned zero.
See the [two captures and failure cases](../../context/waves/2027-01-01-volume-xii/pulses/05-checkpoint.md#search-and-recovery).

## Volume XI results

On [the 1,100-lesson revision](https://github.com/giodl73-repo/TENSOR/commit/394ea5bb21e84da9dae52b7fa06480ff3f06198f), all 18 cases passed. Lesson 1000 still opens the quartic workshop. Lesson 1001 starts the seminar. “1098 calibration” and “1100” both find the requested lesson first. “Nonzero calibration” places the two arithmetic tests fourth. Twelve of fourteen ranked targets come first. All ranked targets fall within their windows. The two cofinite cards have different titles and links. All three empty searches return zero. The [release check](../../context/waves/2027-01-01-volume-xi/pulses/04-release.md) records both negative tests.

## Previous edition

For [the tested course revision](https://github.com/giodl73-repo/TENSOR/commit/b2c097866cfc60cdfaceaca308399d35eed4dbd4),
all ten ranked cases fell within their limits and nine landed first. Searching
for “tensor rank” showed “Pure tensor” followed by “Tensor rank”. The two
cofinite cards had distinguishable titles. All three empty cases returned zero.
See the [failure and recovery checks](../../context/waves/2027-01-01-standalone-course/pulses/pulse-05.md).

The checks cover these queries and visible results. New topics, natural
language questions and learner success need separate evidence. When admitting
a new lesson, replace any obsolete empty case with a new out-of-range number
and test the new destination separately.
