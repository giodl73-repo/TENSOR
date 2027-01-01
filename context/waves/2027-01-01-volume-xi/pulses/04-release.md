# 04 · Find the next lesson and release the edition

## Revision and checks

The course revision is [`394ea5bb21e84da9dae52b7fa06480ff3f06198f`](https://github.com/giodl73-repo/TENSOR/commit/394ea5bb21e84da9dae52b7fa06480ff3f06198f),
tree `121e10f3a32e1be0ffa92728995d8635250d4a38`, based on
`53e1d8cba1a35333e1f2e036d27817cb66359612`. Codex reviewed it on
2027-01-01 UTC. [Lesson and source checks](01-seminar.md),
[save migration](02-skillpaks.md) and the [staged builds](03-edition.md)
cover the files in that tree.

    py -3.12 -X utf8 check_repository.py
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
    git diff --check
    git diff --cached --check
    git diff --check 53e1d8cba1a35333e1f2e036d27817cb66359612 HEAD

All exited 0. The first command checked two invalid prime inputs followed
by the correct counts, 807 documentation links, the independent arithmetic
checks, the oral guide, Lean excerpts, campaign, all reviewed lessons,
study content and examples. CHARTER returned no findings, six roles and
six signals sections. The worktree was clean after the course checkpoint.

A fresh build from the committed tree reproduced all 1,268 files in the
second local site byte for byte, including the hosted map and the student
download. The earlier ZIP and its checksum are added separately by CI.

    git archive --format=zip --output=.local/volume-xi/clean_course-source.zip 394ea5bb21e84da9dae52b7fa06480ff3f06198f
    py -3.12 -X utf8 -m zipfile -e .local/volume-xi/clean_course-source.zip .local/volume-xi/clean_course-source
    py -3.12 -X utf8 .local/volume-xi/clean_course-source/check_repository.py --site .local/volume-xi/clean_course-site

## Search and rejection tests

CHARTER revision `fde6a330c0ea7bb57b070b1046087ed0fa24ed22`.
The [18-case plan](../../../../docs/search/plan.json) had LF-normalized
SHA-256 `3539eea7c905ad3ad602948be315a2cca415759c2255b0fa0817be693145d873`.
The browser adapter refused an early capture while its inputs were still
uncommitted. After the checkpoint, two Playwright installations at 390 px
gave the same observations with SHA-256
`6f507993c52445a19cca2212410e6f9ac3138077cb9b7edf782151435170716d`.

    node capture_search.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json
    node capture_search.cjs .local/browser "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json

Both runs passed. All 14 ranked targets were within their requested
windows. Twelve came first, tensor rank second and the two calibration
tests fourth. The two cofinite cards had distinct titles and destinations.
The out-of-range number 1101, conflicting pair 401 500 and unknown phrase
“xylophone coefficient” produced no results.

In a scratch copy replace the first hit of `lesson-seminar` with the first
hit of `lesson-research-end`. In a second copy keep the correct hit but
change the query from 1001 to 1002.

    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xi/wrong-workshop.json
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xi/wrong-query.json

The first returned 1 and identified the forbidden workshop. The second
returned 2 for the query mismatch. The original results passed again.
This measures the visible order for these queries. A classroom trial
can test how people actually look for the topic.

## Pull request and browser recovery

[PR 3](https://github.com/giodl73-repo/TENSOR/pull/3) first ran against
`2b7befea7cd4866d95c9b2c52c234076be6421d7`. The [course job](https://github.com/giodl73-repo/TENSOR/actions/runs/53166222533/job/164637780209)
reproduced both expected digests on Ubuntu, including 818 documentation
links in this revision. The [browser job](https://github.com/giodl73-repo/TENSOR/actions/runs/53166222533/job/164637779649)
finished the 24 trials but reported a failed request for `die.svg`.
The merge remained pending.

On Chrome 159.0.8154.113, run a local copy of the clean site with a 210 ms
delay on just the response for `skillpaks/die.svg`. The scratch server
listened on 59854. A separate copy responded 404 for that asset on 60139.

    $chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
    node .local/volume-xi/clean_course-source/check_skillpaks_browser.cjs E:/src/tensor/.local/browser $chrome http://127.0.0.1:59854/
    node check_skillpaks_browser.cjs .local/browser $chrome http://127.0.0.1:59854/
    node check_skillpaks_browser.cjs .local/browser $chrome http://127.0.0.1:60139/
    node check_skillpaks_browser.cjs .local/browser $chrome
    node check_skillpaks_browser.cjs C:/src/FOLIO "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" http://127.0.0.1:49645/

The original test reproduced the failure. A local request trace showed an
aborted icon request when the test reloaded immediately after navigating
to a fragment. Start a visitor directly at the invalid Level 25 URL, visit
21 on the same document and also test a fresh arrival at 21. Decode the
icon on every fresh profile. Preserve the failed-request assertions and
include the browser error text. The new test passed with the delay, failed
to decode the missing icon as expected and passed both regular runs.
These changes affect only browser tests and this record. The staged product
and both archive hashes remain unchanged.

## Release procedure

Check the current head and both jobs in the
[course workflow](../../../../.github/workflows/course.yml) before merging.
Match the merge to that revision. The push run repeats the checks before
deployment. Use the published course URL in place of the local server in
the [delivery checks](03-edition.md) and [campaign check](02-skillpaks.md).
Compare the remote archive hashes with both local editions and open the
downloaded final workshop offline. The PR, merge and deployment records
supply the remote revisions and results. Local checks alone cannot
establish public availability.

The authorization covers TENSOR on GitHub and Pages. The reader export
remains staged. Classroom observations, independent research checks and
the question of a twelfth volume stay open.
