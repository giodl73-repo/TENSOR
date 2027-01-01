# 05 · Repeat from a clean checkout

The [course commit](https://github.com/giodl73-repo/TENSOR/commit/64ef67bc93dcd1e91a728424f7ed69e468ec6670)
is `64ef67bc93dcd1e91a728424f7ed69e468ec6670`. The parent is
`31c5e78575c9510acf8341d7320ca3680d6076da` and the tree is
`42699ae83f87f4bd088119e8ff039bde3bbc4b3c`. All release paths
are relative to the independent TENSOR checkout. The base comparison
allowed 311 reviewed file hashes plus six wave files.

    py -3.12 -X utf8 check_repository.py
    py -3.12 -X utf8 check_repository.py --site .local/volume-xiii/site-b
    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check . --json
    git diff --check
    git diff --cached --check

Both forms of the offline check passed. The study check followed 26,549
local links in 1,458 pages. It counted 1,300 concept cards, 49 expanded
foundation lessons and 2,680 illustrations beyond the first volume.
The browser opened all eleven paths and all concept listings with and
without scripts, then checked 1,000 advanced lessons at 360 and 1250 px.
The 20 groups of 100 lesson visits passed the keyboard and concept checks.
CHARTER found no issues. Both whitespace checks passed.

## Search and recovery

CHARTER is pinned to `fde6a330c0ea7bb57b070b1046087ed0fa24ed22`.
The [28-case plan](../../../../docs/search/plan.json) has SHA-256
`76aa210341170a79c51da2d517e3b4e5d1ee934e7c06fb7d6022b54deb90582c`.
Before committing, the [capture adapter](../../../../capture_search.cjs)
refused to record a modified search page under the previous revision
and left the earlier result unchanged.

    $chrome = "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"
    $edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
    node capture_search.cjs .local/browser $chrome
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json
    node capture_search.cjs C:/src/FOLIO $edge
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/search/results.json

At 390 px both captures had the same SHA-256
`175b3e4fa3f3c38a28cef2f46f78c9575bec13733a7ffa2110238b934f33f326`.
The capture includes its Git revision. A documentation-only commit
therefore changes the digest. All 24 ranked cases passed. Twenty-two
were first. Tensor rank was second and nonzero calibration fourth.
The two cofinite concepts retained distinct destinations and visible
titles. The three empty searches returned no results. All five new
targets appeared first, including the norm lab at 1296.

For a failure test, copy the result and substitute the lesson 1200 hit for
the first hit at 1201. On another copy, retain that correct hit but replace
its query with 1202.

    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xiii/wrong-target.json
    E:/src/tensor-coordination/cli-build/debug/charter-search.exe docs/search/plan.json .local/volume-xiii/wrong-query.json

The first exited 1 and reported the forbidden reconstruction workshop.
The second exited 2 for a query mismatch. The intact capture passed
again. Testing spontaneous student vocabulary remains open.

## Clean source and hosted behavior

    git archive --format=zip --output=.local/volume-xiii/clean-xiii.zip 64ef67bc93dcd1e91a728424f7ed69e468ec6670
    py -3.12 -X utf8 .local/volume-xiii/clean.py 64ef67bc93dcd1e91a728424f7ed69e468ec6670

The local driver verified the commit stored in the ZIP, extracted a new
directory and ran the following commands on that copy.

    E:/src/tensor-coordination/cli-build/debug/charter-repo.exe check .local/volume-xiii/clean-xiii --json
    py -3.12 -X utf8 .local/volume-xiii/clean-xiii/check_repository.py --site .local/volume-xiii/clean-xiii-site
    py -3.12 -X utf8 .local/volume-xiii/clean-xiii/check_formal.py --lean E:/src/tensor/.local/volume-xi/toolchain/lean-4.34.1-windows/bin/lean.exe
    py -3.12 -X utf8 .local/volume-xiii/compare-distribution.py
    $local = "http://127.0.0.1:57688/"
    node check_delivery_browser.cjs .local/browser $chrome $local
    node check_seminar_browser.cjs .local/browser $chrome $local
    node check_skillpaks_browser.cjs .local/browser $chrome $local

All 1,498 paths and file bytes matched the integrated working build.
The SHA-256 of the sorted path and hash inventory was
`0660aa942d404585ef5581743590bac23c5752af51f9b5a60a1032165fd6f08c`.
The [three pinned archives and current receipt](04-edition.md#earlier-archives)
matched. CRCs passed for every entry. The complete local Lean audit
and five rejection tests passed on the clean source. A loopback server
exposing the identical site B passed the Chrome download, oral companion
and 32-level campaign checks. The check scripts accept any loopback
address with a trailing slash.

The separate local drivers in this record are temporary inspection
tools. The course, tests, search plan and build scripts are tracked.
Use the [release procedure](06-release.md) for the live endpoint.
